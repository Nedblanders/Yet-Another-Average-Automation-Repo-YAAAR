# SNMP MIB module (CISCO-AUTH-FRAMEWORK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-AUTH-FRAMEWORK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:54 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(CnnEouPostureTokenString,) = mibBuilder.importSymbols(
    "CISCO-NAC-TC-MIB",
    "CnnEouPostureTokenString")

(VlanIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-PRIVATE-VLAN-MIB",
    "VlanIndexOrZero")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,
 ifName) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex",
    "ifName")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 MacAddress,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoAuthFrameworkMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656)
)
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIB.setRevisions(
        ("2013-08-23 00:00",
         "2010-11-17 00:00",
         "2010-04-01 00:00",
         "2009-04-20 00:00",
         "2008-10-24 00:00",
         "2008-08-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIB.setLastUpdated("201308230000Z")
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-ibns@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIB.setDescription("MIB module for Authentication Framework in the system. Authentication Framework provides generic configurations for authentication methods in the system and manage the failover sequence of these methods in a flexible manner.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoAuthControlledDirections(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("both", 0),
          ("in", 1))
    )

    if mibBuilder.loadTexts:
        description = "The controlled direction values for capable ports in Authentication Framework. both: control is required to be exerted over both incoming and outgoing traffic through the controlled port. in : control is required to be exerted over the incoming traffic through the controlled port."


class CiscoAuthControlledPortControl(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("forceUnauthorized", 1),
          ("auto", 2),
          ("forceAuthorized", 3))
    )

    if mibBuilder.loadTexts:
        description = "The authorization control values of Authentication Framework on a controlled port. forceUnauthorized: the controlled port is forced to be unauthorized unconditionally. auto : authorization of the controlled port will be determined by an authentication process. forceAuthorized : The controlled port is forced to be authorized unconditionally."


class CiscoAuthMethod(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("dot1x", 2),
          ("macAuthBypass", 3),
          ("webAuth", 4))
    )

    if mibBuilder.loadTexts:
        description = "The authentication methods and protocols supported in Authentication Framework. other : none of the below. dot1x : 802.1x Protocol. macAuthBypass: MAC Authentication Bypass. webAuth : Web-Proxy Authentication. 'other' is a read only value which can not be used in set operation."


class CiscoAuthMethodList(TextualConvention, OctetString):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The list of authentication methods provided within Authentication Framework. Each octet represents an authentication method which is defined in CiscoAuthMethod. The DESCRIPTION clause of CiscoAuthMethodList objects must fully describe the relationship between methods."


class CiscoAuthHostMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("singleHost", 1),
          ("multiHost", 2),
          ("multiAuth", 3),
          ("multiDomain", 4))
    )

    if mibBuilder.loadTexts:
        description = "The authentication mode of a controlled port. singleHost: port allows one host to connect and authenticate in a single domain. multiHost : port allows multiple hosts to connect. Once a host is authenticated, all remaining hosts are also authenticated in a single domain. multiAuth : port allows multiple hosts to connect. Each host is authenticated separately in a single domain. multiDomain: port allows multiple domains to be authenticated."


# MIB Managed Objects in the order of their OIDs

_CiscoAuthFrameworkMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoAuthFrameworkMIBNotifs = _CiscoAuthFrameworkMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 0)
)
_CiscoAuthFrameworkMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAuthFrameworkMIBObjects = _CiscoAuthFrameworkMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1)
)
_CiscoAuthFrameworkSystem_ObjectIdentity = ObjectIdentity
ciscoAuthFrameworkSystem = _CiscoAuthFrameworkSystem_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1)
)
_CafAaaNoRespRecoveryDelay_Type = Unsigned32
_CafAaaNoRespRecoveryDelay_Object = MibScalar
cafAaaNoRespRecoveryDelay = _CafAaaNoRespRecoveryDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1, 1),
    _CafAaaNoRespRecoveryDelay_Type()
)
cafAaaNoRespRecoveryDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafAaaNoRespRecoveryDelay.setStatus("current")
if mibBuilder.loadTexts:
    cafAaaNoRespRecoveryDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cafAaaNoRespRecoveryDelay.setDescription("Specifies the AAA recovery delay for authentication methods registered in Authentication Framework when AAA server becomes active again after being inactive. A value of zero indicates that AAA recovery delay is disabled in the system.")
_CafAuthMethodRegTable_Object = MibTable
cafAuthMethodRegTable = _CafAuthMethodRegTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cafAuthMethodRegTable.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthMethodRegTable.setDescription("A list of authentication methods which are currrently registered with Authentication Framework. An entry is created by the agent when an authentication method has successfully registered with Authentication Framework. An entry is deleted by the agent upon de-registration of the authentication method.")
_CafAuthMethodRegEntry_Object = MibTableRow
cafAuthMethodRegEntry = _CafAuthMethodRegEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1, 2, 1)
)
cafAuthMethodRegEntry.setIndexNames(
    (0, "CISCO-AUTH-FRAMEWORK-MIB", "cafAuthMethod"),
)
if mibBuilder.loadTexts:
    cafAuthMethodRegEntry.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthMethodRegEntry.setDescription("An entry containing registration information of a particular authentication method with Authentication Framework.")
_CafAuthMethod_Type = CiscoAuthMethod
_CafAuthMethod_Object = MibTableColumn
cafAuthMethod = _CafAuthMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1, 2, 1, 1),
    _CafAuthMethod_Type()
)
cafAuthMethod.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cafAuthMethod.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthMethod.setDescription("The authentication method registered with Authentication Framework.")
_CafAuthMethodDefaultPriority_Type = Unsigned32
_CafAuthMethodDefaultPriority_Object = MibTableColumn
cafAuthMethodDefaultPriority = _CafAuthMethodDefaultPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1, 2, 1, 2),
    _CafAuthMethodDefaultPriority_Type()
)
cafAuthMethodDefaultPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafAuthMethodDefaultPriority.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthMethodDefaultPriority.setDescription("A unique number which indicates the default priority of a authentication method. The default priority is assigned by Authentication Framework during method registration. The method with smallest value has highest priority.")
_CafAuthMethodDefaultExecOrder_Type = Unsigned32
_CafAuthMethodDefaultExecOrder_Object = MibTableColumn
cafAuthMethodDefaultExecOrder = _CafAuthMethodDefaultExecOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1, 2, 1, 3),
    _CafAuthMethodDefaultExecOrder_Type()
)
cafAuthMethodDefaultExecOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafAuthMethodDefaultExecOrder.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthMethodDefaultExecOrder.setDescription("A unique number which indicates the default execution order of a authentication method. The default execution order is assigned by Authentication Framework during method registration. The method with smallest value will be execute first.")


class _CafMacMoveMode_Type(Integer32):
    """Custom type cafMacMoveMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("deny", 1),
          ("permit", 2))
    )


_CafMacMoveMode_Type.__name__ = "Integer32"
_CafMacMoveMode_Object = MibScalar
cafMacMoveMode = _CafMacMoveMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1, 3),
    _CafMacMoveMode_Type()
)
cafMacMoveMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafMacMoveMode.setStatus("current")
if mibBuilder.loadTexts:
    cafMacMoveMode.setDescription("This object specifies the MAC Move configuration for Authentication Framework. deny : When a host is authenticated on one port, that address is not allowed on another authenticated manager-enabled port of the device. permit: Authenticated hosts are allowed to move from one port to another on the same device. When a host moves to a new port, the authenticated session on the original port is deleted, and the host is reauthenticated on the new port.")
_CafCoABouncePortCommandIgnoreEnabled_Type = TruthValue
_CafCoABouncePortCommandIgnoreEnabled_Object = MibScalar
cafCoABouncePortCommandIgnoreEnabled = _CafCoABouncePortCommandIgnoreEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1, 4),
    _CafCoABouncePortCommandIgnoreEnabled_Type()
)
cafCoABouncePortCommandIgnoreEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafCoABouncePortCommandIgnoreEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cafCoABouncePortCommandIgnoreEnabled.setDescription("This object specifies whether the device ignores the bounce port command that sent from RADIUS via Change-of-Authorization (CoA) packets.")
_CafCoADisablePortCommandIgnoreEnabled_Type = TruthValue
_CafCoADisablePortCommandIgnoreEnabled_Object = MibScalar
cafCoADisablePortCommandIgnoreEnabled = _CafCoADisablePortCommandIgnoreEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 1, 5),
    _CafCoADisablePortCommandIgnoreEnabled_Type()
)
cafCoADisablePortCommandIgnoreEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafCoADisablePortCommandIgnoreEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cafCoADisablePortCommandIgnoreEnabled.setDescription("This object specifies whether the device ingores the disable port command that sent from RADIUS via Change-of-Authorization (CoA) packets.")
_CiscoAuthFrwkAuthenticator_ObjectIdentity = ObjectIdentity
ciscoAuthFrwkAuthenticator = _CiscoAuthFrwkAuthenticator_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2)
)
_CafPortConfigTable_Object = MibTable
cafPortConfigTable = _CafPortConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cafPortConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cafPortConfigTable.setDescription("A list of port entries. An entry will exist for each interface which support Authentication Framework feature.")
_CafPortConfigEntry_Object = MibTableRow
cafPortConfigEntry = _CafPortConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1)
)
cafPortConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cafPortConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cafPortConfigEntry.setDescription("An entry containing management information of Authentication Framework applicable to a particular port.")
_CafPortControlledDirection_Type = CiscoAuthControlledDirections
_CafPortControlledDirection_Object = MibTableColumn
cafPortControlledDirection = _CafPortControlledDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 1),
    _CafPortControlledDirection_Type()
)
cafPortControlledDirection.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortControlledDirection.setStatus("current")
if mibBuilder.loadTexts:
    cafPortControlledDirection.setDescription("Specifies the controlled direction of this port.")
_CafPortFallBackProfile_Type = SnmpAdminString
_CafPortFallBackProfile_Object = MibTableColumn
cafPortFallBackProfile = _CafPortFallBackProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 2),
    _CafPortFallBackProfile_Type()
)
cafPortFallBackProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortFallBackProfile.setStatus("current")
if mibBuilder.loadTexts:
    cafPortFallBackProfile.setDescription("Specifies the name of the fallback profile to be used when failing over to Web Proxy Authentication. A zero length string indicates that fallback mechanism to Web Proxy Authentication is disabled in Authentication Framework.")
_CafPortAuthHostMode_Type = CiscoAuthHostMode
_CafPortAuthHostMode_Object = MibTableColumn
cafPortAuthHostMode = _CafPortAuthHostMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 3),
    _CafPortAuthHostMode_Type()
)
cafPortAuthHostMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortAuthHostMode.setStatus("current")
if mibBuilder.loadTexts:
    cafPortAuthHostMode.setDescription("Specifies the authentication host mode for this port.")
_CafPortPreAuthOpenAccess_Type = TruthValue
_CafPortPreAuthOpenAccess_Object = MibTableColumn
cafPortPreAuthOpenAccess = _CafPortPreAuthOpenAccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 4),
    _CafPortPreAuthOpenAccess_Type()
)
cafPortPreAuthOpenAccess.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortPreAuthOpenAccess.setStatus("current")
if mibBuilder.loadTexts:
    cafPortPreAuthOpenAccess.setDescription("Specifies if the Pre-Authentication Open Access feature allows clients/devices to gain network access before authentication is performed. A value of 'true' for this object indicates that client/device is able to gain network access before authentication is performed.")
_CafPortAuthorizeControl_Type = CiscoAuthControlledPortControl
_CafPortAuthorizeControl_Object = MibTableColumn
cafPortAuthorizeControl = _CafPortAuthorizeControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 5),
    _CafPortAuthorizeControl_Type()
)
cafPortAuthorizeControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortAuthorizeControl.setStatus("current")
if mibBuilder.loadTexts:
    cafPortAuthorizeControl.setDescription("Specifies the authorization control for this port.")
_CafPortReauthEnabled_Type = TruthValue
_CafPortReauthEnabled_Object = MibTableColumn
cafPortReauthEnabled = _CafPortReauthEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 6),
    _CafPortReauthEnabled_Type()
)
cafPortReauthEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortReauthEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cafPortReauthEnabled.setDescription("Specifies if reauthentication is enabled for this port.")
_CafPortReauthInterval_Type = Unsigned32
_CafPortReauthInterval_Object = MibTableColumn
cafPortReauthInterval = _CafPortReauthInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 7),
    _CafPortReauthInterval_Type()
)
cafPortReauthInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortReauthInterval.setStatus("current")
if mibBuilder.loadTexts:
    cafPortReauthInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cafPortReauthInterval.setDescription("Specifies the reauthentication interval, after which the port will be reauthenticated if value of the corresponding instance of cafPortReauthEnabled is 'true'. A value of zero indicates that the reauthentication interval is downloaded from AAA server when this port is authenticated.")
_CafPortRestartInterval_Type = Unsigned32
_CafPortRestartInterval_Object = MibTableColumn
cafPortRestartInterval = _CafPortRestartInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 8),
    _CafPortRestartInterval_Type()
)
cafPortRestartInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortRestartInterval.setStatus("current")
if mibBuilder.loadTexts:
    cafPortRestartInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cafPortRestartInterval.setDescription("Specifies the interval after which a further authentication attempt should be made to this port if it is not authorized. A value of zero indicates that no further authentication attempt will be made if this port is unauthorized.")


class _CafPortInactivityTimeout_Type(Integer32):
    """Custom type cafPortInactivityTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 65535),
    )


_CafPortInactivityTimeout_Type.__name__ = "Integer32"
_CafPortInactivityTimeout_Object = MibTableColumn
cafPortInactivityTimeout = _CafPortInactivityTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 9),
    _CafPortInactivityTimeout_Type()
)
cafPortInactivityTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortInactivityTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cafPortInactivityTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cafPortInactivityTimeout.setDescription("Specifies the period of time that a client associating with this port is allowed to be inactive before being terminated. A value of zero indicates that inactivity timeout is disabled on this port. A value of -1 indicates that inactivity timeout is downloaded from the AAA server when this port is authenticated.")


class _CafPortViolationAction_Type(Integer32):
    """Custom type cafPortViolationAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("restrict", 1),
          ("shutdown", 2),
          ("protect", 3),
          ("replace", 4))
    )


_CafPortViolationAction_Type.__name__ = "Integer32"
_CafPortViolationAction_Object = MibTableColumn
cafPortViolationAction = _CafPortViolationAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 1, 1, 10),
    _CafPortViolationAction_Type()
)
cafPortViolationAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortViolationAction.setStatus("current")
if mibBuilder.loadTexts:
    cafPortViolationAction.setDescription("Specifies the action to be taken due to a security violation occurs on this port. restrict: This port will be moved to restricted state. shutdown: This port will be shutdown from Authentication Framework perspective. protect : This port will be moved to protected state. replace : The current authentication session on this port will be terminated and replaced by a new authentication session, upon the detection of security violation on the current authentication session on the port.")
_CafPortMethodTable_Object = MibTable
cafPortMethodTable = _CafPortMethodTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cafPortMethodTable.setStatus("current")
if mibBuilder.loadTexts:
    cafPortMethodTable.setDescription("The table contains a list of port entries. An entry will exist for each port which supports Authentication Framework feature.")
_CafPortMethodEntry_Object = MibTableRow
cafPortMethodEntry = _CafPortMethodEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 2, 1)
)
cafPortMethodEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cafPortMethodEntry.setStatus("current")
if mibBuilder.loadTexts:
    cafPortMethodEntry.setDescription("Entry containing configuration and information of authentication methods for a particular port.")
_CafPortMethodAdminExecOrder_Type = CiscoAuthMethodList
_CafPortMethodAdminExecOrder_Object = MibTableColumn
cafPortMethodAdminExecOrder = _CafPortMethodAdminExecOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 2, 1, 1),
    _CafPortMethodAdminExecOrder_Type()
)
cafPortMethodAdminExecOrder.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortMethodAdminExecOrder.setStatus("current")
if mibBuilder.loadTexts:
    cafPortMethodAdminExecOrder.setDescription("This object specifies the administrative execution order of authentication methods on the port. Methods are executed in the order as specified in the method list. Method which is at the beginning of the method list will be executed first. Method which is at the end of method list will be executed last. A zero length string of this object indicates that no per port execution order configuration has been specified on this port. The actual execution order is based on the value of cafAuthMethodDefaultExecOrder in cafAuthMethodRegTable.")
_CafPortMethodAdminPriority_Type = CiscoAuthMethodList
_CafPortMethodAdminPriority_Object = MibTableColumn
cafPortMethodAdminPriority = _CafPortMethodAdminPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 2, 1, 2),
    _CafPortMethodAdminPriority_Type()
)
cafPortMethodAdminPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafPortMethodAdminPriority.setStatus("current")
if mibBuilder.loadTexts:
    cafPortMethodAdminPriority.setDescription("This object specifies the administrative priority of authentication methods on the port. The priority of each method is assigned based on the method list. Method which is at the beginning of the method list has highest priority. Method which is at the end of method list has lowest priority. A zero length string of this object indicates that no per port method priority configuration has been specified on this port. The actual execution order is based on the value of cafAuthMethodDefaultExecOrder in cafAuthMethodRegTable.")
_CafPortMethodAvailable_Type = CiscoAuthMethodList
_CafPortMethodAvailable_Object = MibTableColumn
cafPortMethodAvailable = _CafPortMethodAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 2, 1, 3),
    _CafPortMethodAvailable_Type()
)
cafPortMethodAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafPortMethodAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cafPortMethodAvailable.setDescription("This object indicates the authentication methods currently available on this port.")
_CafPortMethodOperExecOrder_Type = CiscoAuthMethodList
_CafPortMethodOperExecOrder_Object = MibTableColumn
cafPortMethodOperExecOrder = _CafPortMethodOperExecOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 2, 1, 4),
    _CafPortMethodOperExecOrder_Type()
)
cafPortMethodOperExecOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafPortMethodOperExecOrder.setStatus("current")
if mibBuilder.loadTexts:
    cafPortMethodOperExecOrder.setDescription("This object indicates the operational execution order of authentication methods on this port. Methods are executed in the order as specified in the method list. Method which is at the beginning of the method list will be executed first. Method which is at the end of method list will be executed last.")
_CafPortMethodOperPriority_Type = CiscoAuthMethodList
_CafPortMethodOperPriority_Object = MibTableColumn
cafPortMethodOperPriority = _CafPortMethodOperPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 2, 2, 1, 5),
    _CafPortMethodOperPriority_Type()
)
cafPortMethodOperPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafPortMethodOperPriority.setStatus("current")
if mibBuilder.loadTexts:
    cafPortMethodOperPriority.setDescription("This object indicates the operational priority of authentication methods on this port. Methods have the priority as specified in the method list. Method which is at the beginning of the method list has highest priority. Method which is at the end of method list has lowest priority.")
_CiscoAuthFrameworkEvent_ObjectIdentity = ObjectIdentity
ciscoAuthFrameworkEvent = _CiscoAuthFrameworkEvent_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3)
)
_CafAuthFailedEventPortTable_Object = MibTable
cafAuthFailedEventPortTable = _CafAuthFailedEventPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cafAuthFailedEventPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailedEventPortTable.setDescription("The table contains a list of port entries. An entry will exist for each port which supports Authentication Fail event within the Authentication Framework.")
_CafAuthFailedEventPortEntry_Object = MibTableRow
cafAuthFailedEventPortEntry = _CafAuthFailedEventPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 1, 1)
)
cafAuthFailedEventPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cafAuthFailedEventPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailedEventPortEntry.setDescription("Entry containing management information of Authentication Fail event for a particular port.")
_CafAuthFailedMaxRetry_Type = Unsigned32
_CafAuthFailedMaxRetry_Object = MibTableColumn
cafAuthFailedMaxRetry = _CafAuthFailedMaxRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 1, 1, 1),
    _CafAuthFailedMaxRetry_Type()
)
cafAuthFailedMaxRetry.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafAuthFailedMaxRetry.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailedMaxRetry.setDescription("This object specifies the maximum number of retry should be performed before generating Authentication Fail event. A value of zero indicates that Authentication Fail event will be generated upon authentication fail without any retry.")
_CafAuthFailedNoActionEnabled_Type = TruthValue
_CafAuthFailedNoActionEnabled_Object = MibTableColumn
cafAuthFailedNoActionEnabled = _CafAuthFailedNoActionEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 1, 1, 2),
    _CafAuthFailedNoActionEnabled_Type()
)
cafAuthFailedNoActionEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafAuthFailedNoActionEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailedNoActionEnabled.setDescription("This object specifies whether no action will be performed when an Authentication Fail event occurs. Setting 'true' on this object indicates that no action will be performed when Authentication Fail event occurs. The read-only value 'false' indicates that an action will be performed when an Authentication Fail event occurs.")


class _CafAuthFailedAuthorizedVlan_Type(Integer32):
    """Custom type cafAuthFailedAuthorizedVlan based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 2147483647),
    )


_CafAuthFailedAuthorizedVlan_Type.__name__ = "Integer32"
_CafAuthFailedAuthorizedVlan_Object = MibTableColumn
cafAuthFailedAuthorizedVlan = _CafAuthFailedAuthorizedVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 1, 1, 3),
    _CafAuthFailedAuthorizedVlan_Type()
)
cafAuthFailedAuthorizedVlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafAuthFailedAuthorizedVlan.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailedAuthorizedVlan.setDescription("This object specifies the Authentication Failed VLAN number. The read-only value of -1 indicates that this object is not applicable on this port. The read-only value of zero indicates that this port will not be authorized to any VLAN when Authentication Failed event occurs. Setting a non-zero value on this object indicates that this port will be authorized to the VLAN as specified by this object value, when Authentication Fail event occurs.")
_CafAuthFailedNextMethodEnabled_Type = TruthValue
_CafAuthFailedNextMethodEnabled_Object = MibTableColumn
cafAuthFailedNextMethodEnabled = _CafAuthFailedNextMethodEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 1, 1, 4),
    _CafAuthFailedNextMethodEnabled_Type()
)
cafAuthFailedNextMethodEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafAuthFailedNextMethodEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailedNextMethodEnabled.setDescription("This object specifies whether the next authentication method will be used if an Authentication Fail event is generated by the current authentication method. Setting this object to 'true' indicates that the next available authentication method will be used when Authentication Fail event occurs. The read-only value 'false' indicates that the next available authentication method will not be used when Authentication Fail event occurs.")
_CafClientNoRespEventPortTable_Object = MibTable
cafClientNoRespEventPortTable = _CafClientNoRespEventPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cafClientNoRespEventPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cafClientNoRespEventPortTable.setDescription("The table contains a list of port entries. An entry exists for each port which supports No Response event within the Authentication Framework.")
_CafClientNoRespEventPortEntry_Object = MibTableRow
cafClientNoRespEventPortEntry = _CafClientNoRespEventPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 2, 1)
)
cafClientNoRespEventPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cafClientNoRespEventPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cafClientNoRespEventPortEntry.setDescription("Entry containing management information of No Response event for a particular port.")
_CafClientNoRespNoActionEnabled_Type = TruthValue
_CafClientNoRespNoActionEnabled_Object = MibTableColumn
cafClientNoRespNoActionEnabled = _CafClientNoRespNoActionEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 2, 1, 1),
    _CafClientNoRespNoActionEnabled_Type()
)
cafClientNoRespNoActionEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafClientNoRespNoActionEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cafClientNoRespNoActionEnabled.setDescription("This object specifies whether an action is performed when No Response event occurs. Setting 'true' on this object indicates that no action will be performed when No Response event occurs. The read-only value 'false' of this object indicates that an action will be performed when No Response event occurs.")


class _CafClientNoRespAuthorizedVlan_Type(Integer32):
    """Custom type cafClientNoRespAuthorizedVlan based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 2147483647),
    )


_CafClientNoRespAuthorizedVlan_Type.__name__ = "Integer32"
_CafClientNoRespAuthorizedVlan_Object = MibTableColumn
cafClientNoRespAuthorizedVlan = _CafClientNoRespAuthorizedVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 2, 1, 2),
    _CafClientNoRespAuthorizedVlan_Type()
)
cafClientNoRespAuthorizedVlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafClientNoRespAuthorizedVlan.setStatus("current")
if mibBuilder.loadTexts:
    cafClientNoRespAuthorizedVlan.setDescription("This object specifies the No Response Authorized VLAN number. The read-only value of -1 indicates that this object is not applicable on this port. The read-only value of zero indicates that this port will not be authorized to any VLAN when No Response event occurs. Setting a non-zero value on this object indicates that this port will be authorized to the VLAN as specified by this object value, when No Response event occurs.")
_CafServerEventPortTable_Object = MibTable
cafServerEventPortTable = _CafServerEventPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cafServerEventPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cafServerEventPortTable.setDescription("The table contains a list of port entries. An entry exists for each port which supports AAA Server Reachability event within the Authentication Framework.")
_CafServerEventPortEntry_Object = MibTableRow
cafServerEventPortEntry = _CafServerEventPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 3, 1)
)
cafServerEventPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cafServerEventPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cafServerEventPortEntry.setDescription("Entry containing management information of AAA Server Reachability event for a particular port.")
_CafServerDeadNoActionEnabled_Type = TruthValue
_CafServerDeadNoActionEnabled_Object = MibTableColumn
cafServerDeadNoActionEnabled = _CafServerDeadNoActionEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 3, 1, 1),
    _CafServerDeadNoActionEnabled_Type()
)
cafServerDeadNoActionEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafServerDeadNoActionEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cafServerDeadNoActionEnabled.setDescription("This object indicates whether an action is performed if an AAA Server Reachability event occurs. Setting 'true' on this object indicates that no action will be performed when AAA Server Reachability event occurs. The read-only value 'false' indicates that an action will be performed when AAA Server Reachability event occurs.")
_CafServerDeadRemainAuthorized_Type = TruthValue
_CafServerDeadRemainAuthorized_Object = MibTableColumn
cafServerDeadRemainAuthorized = _CafServerDeadRemainAuthorized_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 3, 1, 2),
    _CafServerDeadRemainAuthorized_Type()
)
cafServerDeadRemainAuthorized.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafServerDeadRemainAuthorized.setStatus("current")
if mibBuilder.loadTexts:
    cafServerDeadRemainAuthorized.setDescription("This object specifies if current authorization will remain unchanged for the port when AAA Server Reachability event occurs. Setting 'true' on this object indicates that current authorization will remain unchanged for the port when AAA Server Reachability event occurs. The read-only value 'false' indicates that the current authorization will not be retained for the port when AAA Server Reachability event occurs.")


class _CafServerDeadAuthorizedVlan_Type(Integer32):
    """Custom type cafServerDeadAuthorizedVlan based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 2147483647),
    )


_CafServerDeadAuthorizedVlan_Type.__name__ = "Integer32"
_CafServerDeadAuthorizedVlan_Object = MibTableColumn
cafServerDeadAuthorizedVlan = _CafServerDeadAuthorizedVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 3, 1, 3),
    _CafServerDeadAuthorizedVlan_Type()
)
cafServerDeadAuthorizedVlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafServerDeadAuthorizedVlan.setStatus("current")
if mibBuilder.loadTexts:
    cafServerDeadAuthorizedVlan.setDescription("This object specifies the AAA Server Reachability Authorized VLAN number. The read-only value of -1 indicates that this object is not applicable on this port. The read-only value of zero indicates that this port will not be authorized to any VLAN when AAA Server Reachability event occurs. Setting a non-zero value on this object indicates that this port will be authorized to the VLAN as specified by this object value, when AAA Server Reachability event occurs.")


class _CafServerAliveAction_Type(Integer32):
    """Custom type cafServerAliveAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("reinitialize", 2))
    )


_CafServerAliveAction_Type.__name__ = "Integer32"
_CafServerAliveAction_Object = MibTableColumn
cafServerAliveAction = _CafServerAliveAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 3, 3, 1, 4),
    _CafServerAliveAction_Type()
)
cafServerAliveAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafServerAliveAction.setStatus("current")
if mibBuilder.loadTexts:
    cafServerAliveAction.setDescription("This object specifies the action applied to the port upon AAA recovery. none : no action will be applied. reinitialize: the port will be reinitialized with the current authentication method.")
_CiscoAuthFrameworkSession_ObjectIdentity = ObjectIdentity
ciscoAuthFrameworkSession = _CiscoAuthFrameworkSession_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4)
)
_CafSessionTable_Object = MibTable
cafSessionTable = _CafSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cafSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionTable.setDescription("The table contains a list of authentication session. An entry is created when an authentication session has successfully created within Authentication Framework. An entry is deleted when an authentication session has been removed.")
_CafSessionEntry_Object = MibTableRow
cafSessionEntry = _CafSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1)
)
cafSessionEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (1, "CISCO-AUTH-FRAMEWORK-MIB", "cafSessionId"),
)
if mibBuilder.loadTexts:
    cafSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionEntry.setDescription("Entry containing management information for a particular authentication session.")


class _CafSessionId_Type(OctetString):
    """Custom type cafSessionId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CafSessionId_Type.__name__ = "OctetString"
_CafSessionId_Object = MibTableColumn
cafSessionId = _CafSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 1),
    _CafSessionId_Type()
)
cafSessionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cafSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionId.setDescription("A unique identifier of the authentication session.")
_CafSessionClientMacAddress_Type = MacAddress
_CafSessionClientMacAddress_Object = MibTableColumn
cafSessionClientMacAddress = _CafSessionClientMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 2),
    _CafSessionClientMacAddress_Type()
)
cafSessionClientMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionClientMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionClientMacAddress.setDescription("Indicates the MAC address of the device associates with the authentication session.")
_CafSessionClientAddrType_Type = InetAddressType
_CafSessionClientAddrType_Object = MibTableColumn
cafSessionClientAddrType = _CafSessionClientAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 3),
    _CafSessionClientAddrType_Type()
)
cafSessionClientAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionClientAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionClientAddrType.setDescription("Indicates the type of Internet address of the client associates with the authentication session.")
_CafSessionClientAddress_Type = InetAddress
_CafSessionClientAddress_Object = MibTableColumn
cafSessionClientAddress = _CafSessionClientAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 4),
    _CafSessionClientAddress_Type()
)
cafSessionClientAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionClientAddress.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionClientAddress.setDescription("Indicates the Internet address of the client associates with the authentication session. The type of this address is determined by the value of cafSessionClientAddrType object.")


class _CafSessionStatus_Type(Integer32):
    """Custom type cafSessionStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("running", 2),
          ("noMethod", 3),
          ("authenticationSuccess", 4),
          ("authenticationFailed", 5),
          ("authorizationSuccess", 6),
          ("authorizationFailed", 7))
    )


_CafSessionStatus_Type.__name__ = "Integer32"
_CafSessionStatus_Object = MibTableColumn
cafSessionStatus = _CafSessionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 5),
    _CafSessionStatus_Type()
)
cafSessionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionStatus.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionStatus.setDescription("Indicates the current status of the authentication session. idle : the session has been initialized and no method has run yet. running : an authentication method is running for this session. noMethod : no authentication method has provided a result for this session. authenticationSuccess: an authentication method has resulted in authentication success for this session. authenticationFailed: an authentication method has resulted in authentication failed for this session. authorizationSuccess: authorization is successful for this session. authorizationFailed : authorization is failed for this session.")


class _CafSessionDomain_Type(Integer32):
    """Custom type cafSessionDomain based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("data", 2),
          ("voice", 3))
    )


_CafSessionDomain_Type.__name__ = "Integer32"
_CafSessionDomain_Object = MibTableColumn
cafSessionDomain = _CafSessionDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 6),
    _CafSessionDomain_Type()
)
cafSessionDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionDomain.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionDomain.setDescription("Indicates the type of domain that the authentication session belongs to. other : none of the below. data : indicates the data domain. voice: indicates the voice domain.")
_CafSessionAuthHostMode_Type = CiscoAuthHostMode
_CafSessionAuthHostMode_Object = MibTableColumn
cafSessionAuthHostMode = _CafSessionAuthHostMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 7),
    _CafSessionAuthHostMode_Type()
)
cafSessionAuthHostMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionAuthHostMode.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionAuthHostMode.setDescription("Indicates the authentication host mode of the port in the authentication session.")
_CafSessionControlledDirection_Type = CiscoAuthControlledDirections
_CafSessionControlledDirection_Object = MibTableColumn
cafSessionControlledDirection = _CafSessionControlledDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 8),
    _CafSessionControlledDirection_Type()
)
cafSessionControlledDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionControlledDirection.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionControlledDirection.setDescription("Indicates the operational controlled directions parameter for this port in the authentication session.")
_CafSessionPostureToken_Type = CnnEouPostureTokenString
_CafSessionPostureToken_Object = MibTableColumn
cafSessionPostureToken = _CafSessionPostureToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 9),
    _CafSessionPostureToken_Type()
)
cafSessionPostureToken.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionPostureToken.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionPostureToken.setDescription("Indicates the posture token associates with the authentication session.")
_CafSessionAuthUserName_Type = SnmpAdminString
_CafSessionAuthUserName_Object = MibTableColumn
cafSessionAuthUserName = _CafSessionAuthUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 10),
    _CafSessionAuthUserName_Type()
)
cafSessionAuthUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionAuthUserName.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionAuthUserName.setDescription("Indicates the name of the authenticated user for the authentication session.")
_CafSessionClientFramedIpPool_Type = SnmpAdminString
_CafSessionClientFramedIpPool_Object = MibTableColumn
cafSessionClientFramedIpPool = _CafSessionClientFramedIpPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 11),
    _CafSessionClientFramedIpPool_Type()
)
cafSessionClientFramedIpPool.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionClientFramedIpPool.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionClientFramedIpPool.setDescription("Indicates the name of the address pool from which the session's client IP address is assigned.")
_CafSessionAuthorizedBy_Type = SnmpAdminString
_CafSessionAuthorizedBy_Object = MibTableColumn
cafSessionAuthorizedBy = _CafSessionAuthorizedBy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 12),
    _CafSessionAuthorizedBy_Type()
)
cafSessionAuthorizedBy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionAuthorizedBy.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionAuthorizedBy.setDescription("Indicates the name of the feature which authorizes the authentication session.")
_CafSessionCriticalTimeLeft_Type = Unsigned32
_CafSessionCriticalTimeLeft_Object = MibTableColumn
cafSessionCriticalTimeLeft = _CafSessionCriticalTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 13),
    _CafSessionCriticalTimeLeft_Type()
)
cafSessionCriticalTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionCriticalTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionCriticalTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    cafSessionCriticalTimeLeft.setDescription("Indicates the leftover time before the next authentication attempt for the authentication session after Server Reachability event occurred. Value zero indicates that this session is currently being authenticated or it is not applicable.")
_CafSessionAuthVlan_Type = VlanIndexOrZero
_CafSessionAuthVlan_Object = MibTableColumn
cafSessionAuthVlan = _CafSessionAuthVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 14),
    _CafSessionAuthVlan_Type()
)
cafSessionAuthVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionAuthVlan.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionAuthVlan.setDescription("Indicates the authorized VLAN applied to the authentication session. Value zero indicates that no authorized VLAN has been applied, or it is not applicable.")
_CafSessionTimeout_Type = Unsigned32
_CafSessionTimeout_Object = MibTableColumn
cafSessionTimeout = _CafSessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 15),
    _CafSessionTimeout_Type()
)
cafSessionTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cafSessionTimeout.setDescription("Indicates the session timeout used by Authentication Framework in the authentication session.")
_CafSessionTimeLeft_Type = Unsigned32
_CafSessionTimeLeft_Object = MibTableColumn
cafSessionTimeLeft = _CafSessionTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 16),
    _CafSessionTimeLeft_Type()
)
cafSessionTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    cafSessionTimeLeft.setDescription("Indicates the leftover time of the current authentication session.")


class _CafSessionTimeoutAction_Type(Integer32):
    """Custom type cafSessionTimeoutAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("terminate", 2),
          ("reauthenticate", 3))
    )


_CafSessionTimeoutAction_Type.__name__ = "Integer32"
_CafSessionTimeoutAction_Object = MibTableColumn
cafSessionTimeoutAction = _CafSessionTimeoutAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 17),
    _CafSessionTimeoutAction_Type()
)
cafSessionTimeoutAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionTimeoutAction.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionTimeoutAction.setDescription("Indicates the timeout action on the authentication session, when value of the corresponding instance of cafSessionTimeLeft reaches zero. unknown : None of the below. terminate : Session will be terminated. reauthenticate: Session will be reauthenticated.")
_CafSessionInactivityTimeout_Type = Unsigned32
_CafSessionInactivityTimeout_Object = MibTableColumn
cafSessionInactivityTimeout = _CafSessionInactivityTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 18),
    _CafSessionInactivityTimeout_Type()
)
cafSessionInactivityTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionInactivityTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionInactivityTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cafSessionInactivityTimeout.setDescription("Indicates the inactivity timeout used by Authentication Framework in the authentication session.")
_CafSessionInactivityTimeLeft_Type = Unsigned32
_CafSessionInactivityTimeLeft_Object = MibTableColumn
cafSessionInactivityTimeLeft = _CafSessionInactivityTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 19),
    _CafSessionInactivityTimeLeft_Type()
)
cafSessionInactivityTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionInactivityTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionInactivityTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    cafSessionInactivityTimeLeft.setDescription("Indicates the leftover time of the inactivity timer of the authentication session.")
_CafSessionReauth_Type = TruthValue
_CafSessionReauth_Object = MibTableColumn
cafSessionReauth = _CafSessionReauth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 20),
    _CafSessionReauth_Type()
)
cafSessionReauth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafSessionReauth.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionReauth.setDescription("The reauthentication control for the authentication session. Setting this object to 'true' cause the current authenticated session to reauthenticate the authenticated client. Setting this object to 'false' has no effect. This object always returns 'false' when being read.")
_CafSessionTerminate_Type = TruthValue
_CafSessionTerminate_Object = MibTableColumn
cafSessionTerminate = _CafSessionTerminate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 21),
    _CafSessionTerminate_Type()
)
cafSessionTerminate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafSessionTerminate.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionTerminate.setDescription("The termination request control for the authentication session. Setting this object to 'true' terminates the current session. Setting this object to 'false' has no effect. This object always returns 'false' when being read.")
_CafSessionVlanGroupName_Type = SnmpAdminString
_CafSessionVlanGroupName_Object = MibTableColumn
cafSessionVlanGroupName = _CafSessionVlanGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 1, 1, 22),
    _CafSessionVlanGroupName_Type()
)
cafSessionVlanGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionVlanGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionVlanGroupName.setDescription("The name of the VLAN group that has been used during VLAN assignment for this session. A zero length string indicates that there is no VLAN group been used during VLAN assignment.")
_CafSessionMethodsInfoTable_Object = MibTable
cafSessionMethodsInfoTable = _CafSessionMethodsInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cafSessionMethodsInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionMethodsInfoTable.setDescription("The table contains a list of authentication method for every authentication session. An entry exists for each authentication method that can authenticate an authentication session within Authentication Framework.")
_CafSessionMethodsInfoEntry_Object = MibTableRow
cafSessionMethodsInfoEntry = _CafSessionMethodsInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 2, 1)
)
cafSessionMethodsInfoEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-AUTH-FRAMEWORK-MIB", "cafSessionId"),
    (0, "CISCO-AUTH-FRAMEWORK-MIB", "cafSessionMethod"),
)
if mibBuilder.loadTexts:
    cafSessionMethodsInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionMethodsInfoEntry.setDescription("Entry containing method information for a particular runnable authentication methods which is associated with a session for an Authentication Framework managed port.")
_CafSessionMethod_Type = CiscoAuthMethod
_CafSessionMethod_Object = MibTableColumn
cafSessionMethod = _CafSessionMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 2, 1, 1),
    _CafSessionMethod_Type()
)
cafSessionMethod.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cafSessionMethod.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionMethod.setDescription("Indicates this authentication method.")


class _CafSessionMethodState_Type(Integer32):
    """Custom type cafSessionMethodState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("notRun", 1),
          ("running", 2),
          ("failedOver", 3),
          ("authcSuccess", 4),
          ("authcFailed", 5))
    )


_CafSessionMethodState_Type.__name__ = "Integer32"
_CafSessionMethodState_Object = MibTableColumn
cafSessionMethodState = _CafSessionMethodState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 4, 2, 1, 2),
    _CafSessionMethodState_Type()
)
cafSessionMethodState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cafSessionMethodState.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionMethodState.setDescription("Indicates the state of this authentication method. notRun : The method has not run for this session. running : The method is running for this session. failedOver : The method has failed and the next method is expected to provide a result. authcSuccess: The method has provided a successful authentication result for this session. authcFailed : The method has provided a failed authentication result for this session.")
_CiscoAuthFrwkNotifControl_ObjectIdentity = ObjectIdentity
ciscoAuthFrwkNotifControl = _CiscoAuthFrwkNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 5)
)
_CafSecurityViolationNotifEnable_Type = TruthValue
_CafSecurityViolationNotifEnable_Object = MibScalar
cafSecurityViolationNotifEnable = _CafSecurityViolationNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 5, 1),
    _CafSecurityViolationNotifEnable_Type()
)
cafSecurityViolationNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafSecurityViolationNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cafSecurityViolationNotifEnable.setDescription("This variable indicates whether the system produces the cafSecurityViolationNotif. A 'false' value will prevent cafSecurityViolationNotif from being generated by this system.")
_CafAuthFailNotifEnable_Type = TruthValue
_CafAuthFailNotifEnable_Object = MibScalar
cafAuthFailNotifEnable = _CafAuthFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 5, 2),
    _CafAuthFailNotifEnable_Type()
)
cafAuthFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cafAuthFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailNotifEnable.setDescription("This object specifies whether the system produces the cafAuthFailNotif. A 'true' value will cause cafAuthFailNotif to be generated by this system when an authentication failure happens. A 'false' value will prevent cafAuthFailNotif from being generated by this system.")
_CiscoAuthFrwkNotifInfo_ObjectIdentity = ObjectIdentity
ciscoAuthFrwkNotifInfo = _CiscoAuthFrwkNotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 6)
)
_CafSecurityViolationClient_Type = MacAddress
_CafSecurityViolationClient_Object = MibScalar
cafSecurityViolationClient = _CafSecurityViolationClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 6, 1),
    _CafSecurityViolationClient_Type()
)
cafSecurityViolationClient.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cafSecurityViolationClient.setStatus("current")
if mibBuilder.loadTexts:
    cafSecurityViolationClient.setDescription("The MAC address included in the notification currently being sent, indicating the client who triggered the security violation notification.")
_CafAuthFailClient_Type = MacAddress
_CafAuthFailClient_Object = MibScalar
cafAuthFailClient = _CafAuthFailClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 1, 6, 2),
    _CafAuthFailClient_Type()
)
cafAuthFailClient.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cafAuthFailClient.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailClient.setDescription("The MAC address included in the cafAuthFailNotif being sent, indicating the client which failed to authenticate.")
_CiscoAuthFrameworkMIBConform_ObjectIdentity = ObjectIdentity
ciscoAuthFrameworkMIBConform = _CiscoAuthFrameworkMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2)
)
_CiscoAuthFrameworkMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAuthFrameworkMIBCompliances = _CiscoAuthFrameworkMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 1)
)
_CiscoAuthFrameworkMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAuthFrameworkMIBGroups = _CiscoAuthFrameworkMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2)
)

# Managed Objects groups

cafAuthMethodRegGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 1)
)
cafAuthMethodRegGroup.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthMethodDefaultPriority"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthMethodDefaultExecOrder"))
)
if mibBuilder.loadTexts:
    cafAuthMethodRegGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthMethodRegGroup.setDescription("A collection of objects that provides registration information of authentication methods in Authentication Framework.")

cafAaaNoRespRecoveryDelayGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 2)
)
cafAaaNoRespRecoveryDelayGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafAaaNoRespRecoveryDelay")
)
if mibBuilder.loadTexts:
    cafAaaNoRespRecoveryDelayGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafAaaNoRespRecoveryDelayGroup.setDescription("A collection of objects that provides AAA recovery delay configuration for Authentication Framework in the system.")

cafAuthPortConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 3)
)
cafAuthPortConfigGroup.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafPortControlledDirection"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortFallBackProfile"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortAuthHostMode"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortPreAuthOpenAccess"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortAuthorizeControl"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortReauthEnabled"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortReauthInterval"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortRestartInterval"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortInactivityTimeout"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortViolationAction"))
)
if mibBuilder.loadTexts:
    cafAuthPortConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthPortConfigGroup.setDescription("A collection of objects that provides configuration of Authentication Framework for capable ports in the system.")

cafPortMethodGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 4)
)
cafPortMethodGroup.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafPortMethodAdminExecOrder"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortMethodAdminPriority"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortMethodAvailable"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortMethodOperExecOrder"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortMethodOperPriority"))
)
if mibBuilder.loadTexts:
    cafPortMethodGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafPortMethodGroup.setDescription("A collection of objects that provides configuration and information of authentication methods within Authentication Framework for capable ports in the system.")

cafAuthFailedEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 5)
)
cafAuthFailedEventGroup.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailedMaxRetry"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailedNoActionEnabled"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailedAuthorizedVlan"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailedNextMethodEnabled"))
)
if mibBuilder.loadTexts:
    cafAuthFailedEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailedEventGroup.setDescription("A collection of objects that provides configuration of Auth-Failed behaviour of Authentication Framework for ports in the system.")

cafClientNoRespEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 6)
)
cafClientNoRespEventGroup.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafClientNoRespNoActionEnabled"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafClientNoRespAuthorizedVlan"))
)
if mibBuilder.loadTexts:
    cafClientNoRespEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafClientNoRespEventGroup.setDescription("A collection of objects that provides configuration of Authentication Framework when no-responsive client is detected on a port in the system.")

cafServerEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 7)
)
cafServerEventGroup.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafServerDeadNoActionEnabled"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafServerDeadRemainAuthorized"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafServerDeadAuthorizedVlan"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafServerAliveAction"))
)
if mibBuilder.loadTexts:
    cafServerEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafServerEventGroup.setDescription("A collection of objects that provides configuration of Authentication Framework when AAA Server Reachability event occurs.")

cafSessionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 8)
)
cafSessionGroup.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionClientMacAddress"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionClientAddrType"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionClientAddress"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionDomain"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionStatus"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionAuthHostMode"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionControlledDirection"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionPostureToken"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionAuthUserName"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionClientFramedIpPool"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionAuthorizedBy"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionCriticalTimeLeft"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionAuthVlan"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionTimeout"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionTimeLeft"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionTimeoutAction"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionInactivityTimeout"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionInactivityTimeLeft"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionReauth"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionTerminate"))
)
if mibBuilder.loadTexts:
    cafSessionGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionGroup.setDescription("A collection of objects that provides authentication session management information for Authentication Framework.")

cafSessionMethodInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 9)
)
cafSessionMethodInfoGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionMethodState")
)
if mibBuilder.loadTexts:
    cafSessionMethodInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionMethodInfoGroup.setDescription("A collection of objects that provides information about authentication methods associate with Authentication Framework 's authentication sessions in the system.")

cafSecViolationNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 10)
)
cafSecViolationNotifEnableGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationNotifEnable")
)
if mibBuilder.loadTexts:
    cafSecViolationNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafSecViolationNotifEnableGroup.setDescription("A collection of objects that provides control over security violation notification for Authentication Framework in the system.")

cafSecurityViolationClientGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 12)
)
cafSecurityViolationClientGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationClient")
)
if mibBuilder.loadTexts:
    cafSecurityViolationClientGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafSecurityViolationClientGroup.setDescription("A collection of objects providing MAC address of the offending client in the security violation notification.")

cafSessionVlanGroupNameGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 13)
)
cafSessionVlanGroupNameGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionVlanGroupName")
)
if mibBuilder.loadTexts:
    cafSessionVlanGroupNameGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafSessionVlanGroupNameGroup.setDescription("A collection of objects providing VLAN group information of authenticated session in Authentication Framework.")

cafMacMoveConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 14)
)
cafMacMoveConfigGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafMacMoveMode")
)
if mibBuilder.loadTexts:
    cafMacMoveConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafMacMoveConfigGroup.setDescription("A collection of objects providing MAC move cofiguration information for Authentication Framework on the device.")

cafCoACommandConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 15)
)
cafCoACommandConfigGroup.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafCoABouncePortCommandIgnoreEnabled"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafCoADisablePortCommandIgnoreEnabled"))
)
if mibBuilder.loadTexts:
    cafCoACommandConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafCoACommandConfigGroup.setDescription("A collection of objects providing configuration information for the device's behaviour on CoA commands.")

cafAuthFailNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 17)
)
cafAuthFailNotifEnableGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailNotifEnable")
)
if mibBuilder.loadTexts:
    cafAuthFailNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailNotifEnableGroup.setDescription("A collection of objects that provides control over authentication failure notification for Authentication Framework in the system.")

cafAuthFailClientGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 18)
)
cafAuthFailClientGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailClient")
)
if mibBuilder.loadTexts:
    cafAuthFailClientGroup.setStatus("current")
if mibBuilder.loadTexts:
    cafAuthFailClientGroup.setDescription("A collection of objects providing MAC address of the failed client in the authentication failure notification.")


# Notification objects

cafSecurityViolationNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 0, 1)
)
cafSecurityViolationNotif.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("IF-MIB", "ifName"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationClient"))
)
if mibBuilder.loadTexts:
    cafSecurityViolationNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafSecurityViolationNotif.setDescription("A cafSecurityViolationNotif is sent if a security violation is detected on a port, and the instance value of cafSecurityViolationNotifEnable is 'true'.")

cafAuthFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 0, 2)
)
cafAuthFailNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailClient"))
)
if mibBuilder.loadTexts:
    cafAuthFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafAuthFailNotif.setDescription("A cafAuthFailNotif is sent if an authentication failure is detected on a port, and the instance value of cafAuthFailNotifEnable is 'true'. ifName contains the name of the interface where the authentication failure happened. cafAuthFailClient contains the mac address of the client which failed to authenticate.")


# Notifications groups

cafSecurityViolationNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 11)
)
cafSecurityViolationNotifGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationNotif")
)
if mibBuilder.loadTexts:
    cafSecurityViolationNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafSecurityViolationNotifGroup.setDescription("A collection of notification providing information about port's security violation in Authentication Framework.")

cafAuthFailNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 2, 16)
)
cafAuthFailNotifGroup.setObjects(
    ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailNotif")
)
if mibBuilder.loadTexts:
    cafAuthFailNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafAuthFailNotifGroup.setDescription("A collection of notification providing information about port's authentication failure in Authentication Framework.")


# Agent capabilities


# Module compliance

ciscoAuthFrameworkMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 1, 1)
)
ciscoAuthFrameworkMIBCompliance.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthMethodRegGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthPortConfigGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortMethodGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionMethodInfoGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAaaNoRespRecoveryDelayGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailedEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafClientNoRespEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafServerEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecViolationNotifEnableGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationNotifGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationClientGroup"))
)
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIBCompliance.setDescription("The compliance statement for entities which implement CISCO-AUTH-FRAMEWORK-MIB.")

ciscoAuthFrameworkMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 1, 2)
)
ciscoAuthFrameworkMIBCompliance2.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthMethodRegGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthPortConfigGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortMethodGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionMethodInfoGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAaaNoRespRecoveryDelayGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailedEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafClientNoRespEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafServerEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecViolationNotifEnableGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationNotifGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationClientGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionVlanGroupNameGroup"))
)
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIBCompliance2.setDescription("The compliance statement for entities which implement CISCO-AUTH-FRAMEWORK-MIB.")

ciscoAuthFrameworkMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 1, 3)
)
ciscoAuthFrameworkMIBCompliance3.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthMethodRegGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthPortConfigGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortMethodGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionMethodInfoGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAaaNoRespRecoveryDelayGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailedEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafClientNoRespEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafServerEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecViolationNotifEnableGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationNotifGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationClientGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionVlanGroupNameGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafMacMoveConfigGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafCoACommandConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIBCompliance3.setDescription("The compliance statement for entities which implement CISCO-AUTH-FRAMEWORK-MIB.")

ciscoAuthFrameworkMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 656, 2, 1, 4)
)
ciscoAuthFrameworkMIBCompliance4.setObjects(
      *(("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthMethodRegGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthPortConfigGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafPortMethodGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionMethodInfoGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAaaNoRespRecoveryDelayGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailedEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafClientNoRespEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafServerEventGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecViolationNotifEnableGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationNotifGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSecurityViolationClientGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafSessionVlanGroupNameGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafMacMoveConfigGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafCoACommandConfigGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailNotifGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailNotifEnableGroup"),
        ("CISCO-AUTH-FRAMEWORK-MIB", "cafAuthFailClientGroup"))
)
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIBCompliance4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAuthFrameworkMIBCompliance4.setDescription("The compliance statement for entities which implement CISCO-AUTH-FRAMEWORK-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-AUTH-FRAMEWORK-MIB",
    **{"CiscoAuthControlledDirections": CiscoAuthControlledDirections,
       "CiscoAuthControlledPortControl": CiscoAuthControlledPortControl,
       "CiscoAuthMethod": CiscoAuthMethod,
       "CiscoAuthMethodList": CiscoAuthMethodList,
       "CiscoAuthHostMode": CiscoAuthHostMode,
       "ciscoAuthFrameworkMIB": ciscoAuthFrameworkMIB,
       "ciscoAuthFrameworkMIBNotifs": ciscoAuthFrameworkMIBNotifs,
       "cafSecurityViolationNotif": cafSecurityViolationNotif,
       "cafAuthFailNotif": cafAuthFailNotif,
       "ciscoAuthFrameworkMIBObjects": ciscoAuthFrameworkMIBObjects,
       "ciscoAuthFrameworkSystem": ciscoAuthFrameworkSystem,
       "cafAaaNoRespRecoveryDelay": cafAaaNoRespRecoveryDelay,
       "cafAuthMethodRegTable": cafAuthMethodRegTable,
       "cafAuthMethodRegEntry": cafAuthMethodRegEntry,
       "cafAuthMethod": cafAuthMethod,
       "cafAuthMethodDefaultPriority": cafAuthMethodDefaultPriority,
       "cafAuthMethodDefaultExecOrder": cafAuthMethodDefaultExecOrder,
       "cafMacMoveMode": cafMacMoveMode,
       "cafCoABouncePortCommandIgnoreEnabled": cafCoABouncePortCommandIgnoreEnabled,
       "cafCoADisablePortCommandIgnoreEnabled": cafCoADisablePortCommandIgnoreEnabled,
       "ciscoAuthFrwkAuthenticator": ciscoAuthFrwkAuthenticator,
       "cafPortConfigTable": cafPortConfigTable,
       "cafPortConfigEntry": cafPortConfigEntry,
       "cafPortControlledDirection": cafPortControlledDirection,
       "cafPortFallBackProfile": cafPortFallBackProfile,
       "cafPortAuthHostMode": cafPortAuthHostMode,
       "cafPortPreAuthOpenAccess": cafPortPreAuthOpenAccess,
       "cafPortAuthorizeControl": cafPortAuthorizeControl,
       "cafPortReauthEnabled": cafPortReauthEnabled,
       "cafPortReauthInterval": cafPortReauthInterval,
       "cafPortRestartInterval": cafPortRestartInterval,
       "cafPortInactivityTimeout": cafPortInactivityTimeout,
       "cafPortViolationAction": cafPortViolationAction,
       "cafPortMethodTable": cafPortMethodTable,
       "cafPortMethodEntry": cafPortMethodEntry,
       "cafPortMethodAdminExecOrder": cafPortMethodAdminExecOrder,
       "cafPortMethodAdminPriority": cafPortMethodAdminPriority,
       "cafPortMethodAvailable": cafPortMethodAvailable,
       "cafPortMethodOperExecOrder": cafPortMethodOperExecOrder,
       "cafPortMethodOperPriority": cafPortMethodOperPriority,
       "ciscoAuthFrameworkEvent": ciscoAuthFrameworkEvent,
       "cafAuthFailedEventPortTable": cafAuthFailedEventPortTable,
       "cafAuthFailedEventPortEntry": cafAuthFailedEventPortEntry,
       "cafAuthFailedMaxRetry": cafAuthFailedMaxRetry,
       "cafAuthFailedNoActionEnabled": cafAuthFailedNoActionEnabled,
       "cafAuthFailedAuthorizedVlan": cafAuthFailedAuthorizedVlan,
       "cafAuthFailedNextMethodEnabled": cafAuthFailedNextMethodEnabled,
       "cafClientNoRespEventPortTable": cafClientNoRespEventPortTable,
       "cafClientNoRespEventPortEntry": cafClientNoRespEventPortEntry,
       "cafClientNoRespNoActionEnabled": cafClientNoRespNoActionEnabled,
       "cafClientNoRespAuthorizedVlan": cafClientNoRespAuthorizedVlan,
       "cafServerEventPortTable": cafServerEventPortTable,
       "cafServerEventPortEntry": cafServerEventPortEntry,
       "cafServerDeadNoActionEnabled": cafServerDeadNoActionEnabled,
       "cafServerDeadRemainAuthorized": cafServerDeadRemainAuthorized,
       "cafServerDeadAuthorizedVlan": cafServerDeadAuthorizedVlan,
       "cafServerAliveAction": cafServerAliveAction,
       "ciscoAuthFrameworkSession": ciscoAuthFrameworkSession,
       "cafSessionTable": cafSessionTable,
       "cafSessionEntry": cafSessionEntry,
       "cafSessionId": cafSessionId,
       "cafSessionClientMacAddress": cafSessionClientMacAddress,
       "cafSessionClientAddrType": cafSessionClientAddrType,
       "cafSessionClientAddress": cafSessionClientAddress,
       "cafSessionStatus": cafSessionStatus,
       "cafSessionDomain": cafSessionDomain,
       "cafSessionAuthHostMode": cafSessionAuthHostMode,
       "cafSessionControlledDirection": cafSessionControlledDirection,
       "cafSessionPostureToken": cafSessionPostureToken,
       "cafSessionAuthUserName": cafSessionAuthUserName,
       "cafSessionClientFramedIpPool": cafSessionClientFramedIpPool,
       "cafSessionAuthorizedBy": cafSessionAuthorizedBy,
       "cafSessionCriticalTimeLeft": cafSessionCriticalTimeLeft,
       "cafSessionAuthVlan": cafSessionAuthVlan,
       "cafSessionTimeout": cafSessionTimeout,
       "cafSessionTimeLeft": cafSessionTimeLeft,
       "cafSessionTimeoutAction": cafSessionTimeoutAction,
       "cafSessionInactivityTimeout": cafSessionInactivityTimeout,
       "cafSessionInactivityTimeLeft": cafSessionInactivityTimeLeft,
       "cafSessionReauth": cafSessionReauth,
       "cafSessionTerminate": cafSessionTerminate,
       "cafSessionVlanGroupName": cafSessionVlanGroupName,
       "cafSessionMethodsInfoTable": cafSessionMethodsInfoTable,
       "cafSessionMethodsInfoEntry": cafSessionMethodsInfoEntry,
       "cafSessionMethod": cafSessionMethod,
       "cafSessionMethodState": cafSessionMethodState,
       "ciscoAuthFrwkNotifControl": ciscoAuthFrwkNotifControl,
       "cafSecurityViolationNotifEnable": cafSecurityViolationNotifEnable,
       "cafAuthFailNotifEnable": cafAuthFailNotifEnable,
       "ciscoAuthFrwkNotifInfo": ciscoAuthFrwkNotifInfo,
       "cafSecurityViolationClient": cafSecurityViolationClient,
       "cafAuthFailClient": cafAuthFailClient,
       "ciscoAuthFrameworkMIBConform": ciscoAuthFrameworkMIBConform,
       "ciscoAuthFrameworkMIBCompliances": ciscoAuthFrameworkMIBCompliances,
       "ciscoAuthFrameworkMIBCompliance": ciscoAuthFrameworkMIBCompliance,
       "ciscoAuthFrameworkMIBCompliance2": ciscoAuthFrameworkMIBCompliance2,
       "ciscoAuthFrameworkMIBCompliance3": ciscoAuthFrameworkMIBCompliance3,
       "ciscoAuthFrameworkMIBCompliance4": ciscoAuthFrameworkMIBCompliance4,
       "ciscoAuthFrameworkMIBGroups": ciscoAuthFrameworkMIBGroups,
       "cafAuthMethodRegGroup": cafAuthMethodRegGroup,
       "cafAaaNoRespRecoveryDelayGroup": cafAaaNoRespRecoveryDelayGroup,
       "cafAuthPortConfigGroup": cafAuthPortConfigGroup,
       "cafPortMethodGroup": cafPortMethodGroup,
       "cafAuthFailedEventGroup": cafAuthFailedEventGroup,
       "cafClientNoRespEventGroup": cafClientNoRespEventGroup,
       "cafServerEventGroup": cafServerEventGroup,
       "cafSessionGroup": cafSessionGroup,
       "cafSessionMethodInfoGroup": cafSessionMethodInfoGroup,
       "cafSecViolationNotifEnableGroup": cafSecViolationNotifEnableGroup,
       "cafSecurityViolationNotifGroup": cafSecurityViolationNotifGroup,
       "cafSecurityViolationClientGroup": cafSecurityViolationClientGroup,
       "cafSessionVlanGroupNameGroup": cafSessionVlanGroupNameGroup,
       "cafMacMoveConfigGroup": cafMacMoveConfigGroup,
       "cafCoACommandConfigGroup": cafCoACommandConfigGroup,
       "cafAuthFailNotifGroup": cafAuthFailNotifGroup,
       "cafAuthFailNotifEnableGroup": cafAuthFailNotifEnableGroup,
       "cafAuthFailClientGroup": cafAuthFailClientGroup}
)
