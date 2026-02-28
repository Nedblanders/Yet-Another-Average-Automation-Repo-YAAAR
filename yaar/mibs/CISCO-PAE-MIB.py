# SNMP MIB module (CISCO-PAE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PAE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:55:49 2026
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

(CnnEouPostureToken,
 CnnEouPostureTokenString) = mibBuilder.importSymbols(
    "CISCO-NAC-TC-MIB",
    "CnnEouPostureToken",
    "CnnEouPostureTokenString")

(CpgPolicyNameOrEmpty,) = mibBuilder.importSymbols(
    "CISCO-POLICY-GROUP-MIB",
    "CpgPolicyNameOrEmpty")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoURLString,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString")

(VlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex")

(PaeControlledPortStatus,
 dot1xAuthConfigEntry,
 dot1xAuthPaeState,
 dot1xPaePortEntry,
 dot1xPaePortNumber) = mibBuilder.importSymbols(
    "IEEE8021-PAE-MIB",
    "PaeControlledPortStatus",
    "dot1xAuthConfigEntry",
    "dot1xAuthPaeState",
    "dot1xPaePortEntry",
    "dot1xPaePortNumber")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoPaeMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220)
)
if mibBuilder.loadTexts:
    ciscoPaeMIB.setRevisions(
        ("2009-12-10 00:00",
         "2008-07-07 00:00",
         "2008-04-09 00:00",
         "2007-04-25 00:00",
         "2007-04-16 00:00",
         "2007-01-27 00:00",
         "2005-09-22 00:00",
         "2004-04-23 00:00",
         "2004-04-01 00:00",
         "2003-04-08 00:00",
         "2002-10-16 00:00",
         "2001-05-24 10:16")
    )
if mibBuilder.loadTexts:
    ciscoPaeMIB.setLastUpdated("200912100000Z")
if mibBuilder.loadTexts:
    ciscoPaeMIB.setOrganization("Cisco System, Inc.")
if mibBuilder.loadTexts:
    ciscoPaeMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ibns@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPaeMIB.setDescription("Cisco Port Access Entity (PAE) module for managing IEEE Std 802.1x. This MIB provides Port Access Entity information that are either excluded by IEEE8021-PAE-MIB or specific to Cisco products.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ReAuthPeriodSource(TextualConvention, Integer32):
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
        *(("local", 1),
          ("server", 2),
          ("auto", 3))
    )

    if mibBuilder.loadTexts:
        description = "Source of the reAuthPeriod constant, used by the 802.1x Reauthentication Timer state machine. local : local configured reauthentication period specified by the object dot1xAuthReAuthPeriod will be used. server: the reauthentication period will be received from the Authentication server. auto : source of reauthentication period will be decided by the system."


class CpaeAuthState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("initialize", 2),
          ("disconnected", 3),
          ("connecting", 4),
          ("authenticating", 5),
          ("authenticated", 6),
          ("aborting", 7),
          ("held", 8),
          ("forceAuth", 9),
          ("forceUnauth", 10),
          ("guestVlan", 11),
          ("authFailVlan", 12),
          ("criticalAuth", 13),
          ("ipAwaiting", 14),
          ("policyConfig", 15),
          ("authFinished", 16),
          ("restart", 17),
          ("authFallback", 18),
          ("authCResult", 19),
          ("authZSuccess", 20))
    )

    if mibBuilder.loadTexts:
        description = "The Authenticator PAE state machine value. other :None of the following states. initialize :The PAE state machine is being initialized. disconnected :An explicit logoff request is received from the Supplicant, or the number of permissible reauthentication attempts has been exceeded. connecting :Attempting to establish a communication with a Supplicant. authenticating:A Supplicant is being authenticated. authenticated :The Authenticator has successfully authenticated the Supplicant. aborting :The authentication process is prematurely aborted due to receipt of a reauthentication request, or an EAPOL-Start frame, or an EAPOL-Logoff frame, or an authTimeout. held :The state machine ignores and discards all EAPOL packets, so as to discourage brute force attacks. This state is entered from the 'authenticating' state following an authentication failure. At the expiration of the quietWhile timer, the state machine transitions to the 'connecting' state. forceAuth :The port is set to Authorized, and a canned EAP Success packet is sent to the Supplicant. forceUnauth :The port is set to Unauthorized, and a canned EAP Failure packet is sent to the Supplicant. If EAP-Start messages are received from the Supplicant, the state is re-entered and further EAP Failure messages are sent. guestVlan :The port has been moved to a configured Guest VLAN. authFailVlan :The port has been moved to a configured Authentication Failed VLAN. criticalAuth :The port has been authorized by Critical Authentication because RADIUS server is not reachable, or does not response. ipAwaiting :The port is waiting for an IP address from DHCP server. policyConfig :This state is entered from 'ipAwaiting' state if an IP address is received and the corresponding policies are being installed. authFinished :The port is set to Authorized by MAC Authentication Bypass feature. restart :The PAE state machine has been restarted. authFallback :Fallback mechanism is applied to the authentication process. authCResult :Authentication completed and the validity of the authorization features is checked. authZSuccess :Authorization policies based on the authentication result are applied. If the policies are applied successfully then the port is authorized otherwise unauthorized."


# MIB Managed Objects in the order of their OIDs

_CpaeMIBNotification_ObjectIdentity = ObjectIdentity
cpaeMIBNotification = _CpaeMIBNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 0)
)
_CpaeMIBObject_ObjectIdentity = ObjectIdentity
cpaeMIBObject = _CpaeMIBObject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1)
)
_CpaePortTable_Object = MibTable
cpaePortTable = _CpaePortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1)
)
if mibBuilder.loadTexts:
    cpaePortTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortTable.setReference("802.1X-2001 9.6.1, 802.1X-2004 9.6.1")
if mibBuilder.loadTexts:
    cpaePortTable.setDescription("A table of system level information for each port supported by the Port Access Entity. An entry appears in this table for each PAE port of this system. This table contains additional objects for the dot1xPaePortTable.")
_CpaePortEntry_Object = MibTableRow
cpaePortEntry = _CpaePortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cpaePortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortEntry.setDescription("An entry containing additional management information applicable to a particular PAE port.")
_CpaeMultipleHost_Type = TruthValue
_CpaeMultipleHost_Object = MibTableColumn
cpaeMultipleHost = _CpaeMultipleHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 1),
    _CpaeMultipleHost_Type()
)
cpaeMultipleHost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMultipleHost.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpaeMultipleHost.setDescription("Specifies whether the port allows multiple-host connection or not.")


class _CpaePortMode_Type(Integer32):
    """Custom type cpaePortMode based on Integer32"""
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
          ("other", 4))
    )


_CpaePortMode_Type.__name__ = "Integer32"
_CpaePortMode_Object = MibTableColumn
cpaePortMode = _CpaePortMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 2),
    _CpaePortMode_Type()
)
cpaePortMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaePortMode.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortMode.setDescription("Specifies the current mode of dot1x operation on the port. singleHost(1): port allows one host to connect and authenticate. multiHost(2) : port allows multiple hosts to connect. Once a host is authenticated, all remaining hosts are also authorized. multiAuth(3) : port allows multiple hosts to connect and each host is authenticated. other(4) : none of the above. This is a read-only value which can not be used in set operation. If the port security feature is enabled on the interface, the configuration of the port security (such as the number of the hosts allowed, the security violation action, etc) will apply to the interface.")
_CpaeGuestVlanNumber_Type = VlanIndex
_CpaeGuestVlanNumber_Object = MibTableColumn
cpaeGuestVlanNumber = _CpaeGuestVlanNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 3),
    _CpaeGuestVlanNumber_Type()
)
cpaeGuestVlanNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeGuestVlanNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpaeGuestVlanNumber.setDescription("Specifies the Guest Vlan of the interface. An interface with cpaePortMode value of 'singleHost' will be moved to its Guest Vlan if the supplicant on the interface is not capable of IEEE-802.1x authentication. A value of zero for this object indicates no Guest Vlan configured for the interface.")
_CpaeInGuestVlan_Type = TruthValue
_CpaeInGuestVlan_Object = MibTableColumn
cpaeInGuestVlan = _CpaeInGuestVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 4),
    _CpaeInGuestVlan_Type()
)
cpaeInGuestVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeInGuestVlan.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpaeInGuestVlan.setDescription("Indicates whether the interface is in its Guest Vlan or not. The object is deprecated in favor of newly added object cpaePortOperVlanType.")
_CpaeShutdownTimeoutEnabled_Type = TruthValue
_CpaeShutdownTimeoutEnabled_Object = MibTableColumn
cpaeShutdownTimeoutEnabled = _CpaeShutdownTimeoutEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 5),
    _CpaeShutdownTimeoutEnabled_Type()
)
cpaeShutdownTimeoutEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeShutdownTimeoutEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeShutdownTimeoutEnabled.setDescription("Specifies whether shutdown timeout feature is enabled on the interface.")
_CpaePortAuthFailVlan_Type = VlanIndex
_CpaePortAuthFailVlan_Object = MibTableColumn
cpaePortAuthFailVlan = _CpaePortAuthFailVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 6),
    _CpaePortAuthFailVlan_Type()
)
cpaePortAuthFailVlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaePortAuthFailVlan.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortAuthFailVlan.setDescription("Specifies the Auth-Fail (Authentication Fail) Vlan of the port. A port is moved to Auth-Fail Vlan if the supplicant which support IEEE-802.1x authentication is unsuccessfully authenticated. A value of zero for this object indicates no Auth-Fail Vlan configured for the port.")
_CpaePortOperVlan_Type = VlanIndex
_CpaePortOperVlan_Object = MibTableColumn
cpaePortOperVlan = _CpaePortOperVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 7),
    _CpaePortOperVlan_Type()
)
cpaePortOperVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaePortOperVlan.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortOperVlan.setDescription("The VlanIndex of the Vlan which is assigned to this port via IEEE-802.1x and related methods of authentication supported by the system. A value of zero for this object indicates that no Vlan is assigned to this port via IEEE-802.1x authentication.")


class _CpaePortOperVlanType_Type(Integer32):
    """Custom type cpaePortOperVlanType based on Integer32"""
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
          ("none", 2),
          ("guest", 3),
          ("authFail", 4))
    )


_CpaePortOperVlanType_Type.__name__ = "Integer32"
_CpaePortOperVlanType_Object = MibTableColumn
cpaePortOperVlanType = _CpaePortOperVlanType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 8),
    _CpaePortOperVlanType_Type()
)
cpaePortOperVlanType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaePortOperVlanType.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortOperVlanType.setDescription("The type of the Vlan which is assigned to this port via IEEE-802.1x and related methods of authentication supported by the system. A value of 'other' for this object indicates type of Vlan assigned to this port; via IEEE-802.1x authentication; is other than the ones specified by listed enumerations for this object. A value of 'none' for this object indicates that there is no Vlan assigned to this port via IEEE-802.1x authentication. For such a case, corresponding value of cpaePortOperVlan object will be zero. A value of 'guest' for this object indicates that Vlan assigned to this port; via IEEE-802.1x authentication; is of type Guest Vlan and specified by the object cpaeGuestVlanNumber for this entry. A value of 'authFail' for this object indicates that Vlan assigned to this port; via IEEE-802.1x authentication; is of type Auth-Fail Vlan and specified by the object cpaePortAuthFailVlan for this entry.")
_CpaeAuthFailVlanMaxAttempts_Type = Unsigned32
_CpaeAuthFailVlanMaxAttempts_Object = MibTableColumn
cpaeAuthFailVlanMaxAttempts = _CpaeAuthFailVlanMaxAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 9),
    _CpaeAuthFailVlanMaxAttempts_Type()
)
cpaeAuthFailVlanMaxAttempts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeAuthFailVlanMaxAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthFailVlanMaxAttempts.setDescription("Specifies the maximum number of authentication attempts should be made before the port is moved into the Auth-Fail Vlan.")


class _CpaePortCapabilitiesEnabled_Type(Bits):
    """Custom type cpaePortCapabilitiesEnabled based on Bits"""
    namedValues = NamedValues(
        *(("authenticator", 0),
          ("supplicant", 1))
    )

_CpaePortCapabilitiesEnabled_Type.__name__ = "Bits"
_CpaePortCapabilitiesEnabled_Object = MibTableColumn
cpaePortCapabilitiesEnabled = _CpaePortCapabilitiesEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 1, 1, 10),
    _CpaePortCapabilitiesEnabled_Type()
)
cpaePortCapabilitiesEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaePortCapabilitiesEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortCapabilitiesEnabled.setReference("802.1X-2001 9.6.1, PAE Capabilities, 802.1X-2004 9.6.1, PAE Capabilities")
if mibBuilder.loadTexts:
    cpaePortCapabilitiesEnabled.setDescription("Specifies the type of PAE functionality of the port which are enabled. authenticator: PAE Authenticator functions are enabled. supplicant : PAE Supplicant functions are enabled. Only those supported PAE functions which are listed in the corresponding instance of dot1xPaePortCapabilities can be enabled.")
_CpaeGuestVlanId_Type = VlanIndex
_CpaeGuestVlanId_Object = MibScalar
cpaeGuestVlanId = _CpaeGuestVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 2),
    _CpaeGuestVlanId_Type()
)
cpaeGuestVlanId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeGuestVlanId.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpaeGuestVlanId.setDescription("Specifies the Guest Vlan of the system. An interface with cpaePortMode value of 'singleHost' will be moved to Guest Vlan if the supplicant on the interface is not IEEE-802.1x capable. A value of zero indicates no Guest Vlan configured in the system. If the platform supports per-port guest Vlan ID configuration, this object is not instantiated.")


class _CpaeShutdownTimeout_Type(Unsigned32):
    """Custom type cpaeShutdownTimeout based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpaeShutdownTimeout_Type.__name__ = "Unsigned32"
_CpaeShutdownTimeout_Object = MibScalar
cpaeShutdownTimeout = _CpaeShutdownTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 3),
    _CpaeShutdownTimeout_Type()
)
cpaeShutdownTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeShutdownTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cpaeShutdownTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeShutdownTimeout.setDescription("Specifies the shutdown timeout interval to enable the interface automatically in case it is shutdown due to security violation. If the value of this object is 0, the interfaces shutdown due to the security violation will not be enabled automatically. The value of this object is applicable to the interface only when cpaeShutdownTimeoutEnabled is 'true', and port security feature is disabled on the interface.")
_CpaeRadiusAccountingEnabled_Type = TruthValue
_CpaeRadiusAccountingEnabled_Object = MibScalar
cpaeRadiusAccountingEnabled = _CpaeRadiusAccountingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 4),
    _CpaeRadiusAccountingEnabled_Type()
)
cpaeRadiusAccountingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeRadiusAccountingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeRadiusAccountingEnabled.setDescription("Specifies if RADIUS accounting is enabled for 802.1x on this devices.")
_CpaeUserGroupTable_Object = MibTable
cpaeUserGroupTable = _CpaeUserGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 5)
)
if mibBuilder.loadTexts:
    cpaeUserGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupTable.setDescription("A table of Group Manager and authenticated users information on the device.")
_CpaeUserGroupEntry_Object = MibTableRow
cpaeUserGroupEntry = _CpaeUserGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 5, 1)
)
cpaeUserGroupEntry.setIndexNames(
    (0, "CISCO-PAE-MIB", "cpaeUserGroupName"),
    (0, "CISCO-PAE-MIB", "cpaeUserGroupUserIndex"),
)
if mibBuilder.loadTexts:
    cpaeUserGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupEntry.setDescription("Information about an 802.1x authenticated user on the devices.")


class _CpaeUserGroupName_Type(SnmpAdminString):
    """Custom type cpaeUserGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CpaeUserGroupName_Type.__name__ = "SnmpAdminString"
_CpaeUserGroupName_Object = MibTableColumn
cpaeUserGroupName = _CpaeUserGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 5, 1, 1),
    _CpaeUserGroupName_Type()
)
cpaeUserGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpaeUserGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupName.setDescription("Specifies the name of the group that the user belongs to.")
_CpaeUserGroupUserIndex_Type = Unsigned32
_CpaeUserGroupUserIndex_Object = MibTableColumn
cpaeUserGroupUserIndex = _CpaeUserGroupUserIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 5, 1, 2),
    _CpaeUserGroupUserIndex_Type()
)
cpaeUserGroupUserIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpaeUserGroupUserIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupUserIndex.setDescription("The index of an user within a group.")
_CpaeUserGroupUserName_Type = SnmpAdminString
_CpaeUserGroupUserName_Object = MibTableColumn
cpaeUserGroupUserName = _CpaeUserGroupUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 5, 1, 3),
    _CpaeUserGroupUserName_Type()
)
cpaeUserGroupUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeUserGroupUserName.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupUserName.setDescription("Specifies the name of the user authenticated on a port of the device.")
_CpaeUserGroupUserAddrType_Type = InetAddressType
_CpaeUserGroupUserAddrType_Object = MibTableColumn
cpaeUserGroupUserAddrType = _CpaeUserGroupUserAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 5, 1, 4),
    _CpaeUserGroupUserAddrType_Type()
)
cpaeUserGroupUserAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeUserGroupUserAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupUserAddrType.setDescription("Specifies the type of address used to determine the address of the user.")
_CpaeUserGroupUserAddr_Type = InetAddress
_CpaeUserGroupUserAddr_Object = MibTableColumn
cpaeUserGroupUserAddr = _CpaeUserGroupUserAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 5, 1, 5),
    _CpaeUserGroupUserAddr_Type()
)
cpaeUserGroupUserAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeUserGroupUserAddr.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupUserAddr.setDescription("Specifies the address of the host that the user logging from.")
_CpaeUserGroupUserInterface_Type = InterfaceIndex
_CpaeUserGroupUserInterface_Object = MibTableColumn
cpaeUserGroupUserInterface = _CpaeUserGroupUserInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 5, 1, 6),
    _CpaeUserGroupUserInterface_Type()
)
cpaeUserGroupUserInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeUserGroupUserInterface.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupUserInterface.setDescription("Specifies the interface index that the user is authenticated on.")
_CpaeUserGroupUserVlan_Type = VlanIndex
_CpaeUserGroupUserVlan_Object = MibTableColumn
cpaeUserGroupUserVlan = _CpaeUserGroupUserVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 5, 1, 7),
    _CpaeUserGroupUserVlan_Type()
)
cpaeUserGroupUserVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeUserGroupUserVlan.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupUserVlan.setDescription("Specifies the vlan that the user belongs to.")
_CpaeAuthFailUserTable_Object = MibTable
cpaeAuthFailUserTable = _CpaeAuthFailUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 6)
)
if mibBuilder.loadTexts:
    cpaeAuthFailUserTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthFailUserTable.setDescription("A table to list user information for each port on the system supported by the Port Access Entity and assigned to Auth-Fail Vlan.")
_CpaeAuthFailUserEntry_Object = MibTableRow
cpaeAuthFailUserEntry = _CpaeAuthFailUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 6, 1)
)
cpaeAuthFailUserEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    cpaeAuthFailUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthFailUserEntry.setDescription("An entry appears in this table for each PAE port on the system which is assigned to Vlan of type 'authFail' via IEEE-802.1x authentication.")
_CpaeAuthFailUserName_Type = SnmpAdminString
_CpaeAuthFailUserName_Object = MibTableColumn
cpaeAuthFailUserName = _CpaeAuthFailUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 6, 1, 1),
    _CpaeAuthFailUserName_Type()
)
cpaeAuthFailUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeAuthFailUserName.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthFailUserName.setDescription("Indicates the name of the user who failed IEEE-802.1x authentication and hence now assigned to Auth-Fail Vlan. The Auth-Fail Vlan to which the user belongs is determined by the value of object cpaePortAuthFailVlan for this port.")
_CpaeNotificationControl_ObjectIdentity = ObjectIdentity
cpaeNotificationControl = _CpaeNotificationControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 7)
)
_CpaeNoGuestVlanNotifEnable_Type = TruthValue
_CpaeNoGuestVlanNotifEnable_Object = MibScalar
cpaeNoGuestVlanNotifEnable = _CpaeNoGuestVlanNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 7, 1),
    _CpaeNoGuestVlanNotifEnable_Type()
)
cpaeNoGuestVlanNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeNoGuestVlanNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeNoGuestVlanNotifEnable.setDescription("This object specifies whether the system produces the cpaeNoGuestVlanNotif. A 'false' value will prevent cpaeNoGuestVlanNotif from being generated by this system.")
_CpaeNoAuthFailVlanNotifEnable_Type = TruthValue
_CpaeNoAuthFailVlanNotifEnable_Object = MibScalar
cpaeNoAuthFailVlanNotifEnable = _CpaeNoAuthFailVlanNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 7, 2),
    _CpaeNoAuthFailVlanNotifEnable_Type()
)
cpaeNoAuthFailVlanNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeNoAuthFailVlanNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeNoAuthFailVlanNotifEnable.setDescription("This object specifies whether the system produces the cpaeNoAuthFailVlanNotif. A 'false' value will prevent cpaeNoAuthFailVlanNotif from being generated by this system.")
_CpaeGuestVlanNotifEnable_Type = TruthValue
_CpaeGuestVlanNotifEnable_Object = MibScalar
cpaeGuestVlanNotifEnable = _CpaeGuestVlanNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 7, 3),
    _CpaeGuestVlanNotifEnable_Type()
)
cpaeGuestVlanNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeGuestVlanNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeGuestVlanNotifEnable.setDescription("This object specifies whether the system produces the cpaeGuestVlanNotif. A 'false' value will prevent cpaeGuestVlanNotif from being generated by this system.")
_CpaeAuthFailVlanNotifEnable_Type = TruthValue
_CpaeAuthFailVlanNotifEnable_Object = MibScalar
cpaeAuthFailVlanNotifEnable = _CpaeAuthFailVlanNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 7, 4),
    _CpaeAuthFailVlanNotifEnable_Type()
)
cpaeAuthFailVlanNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeAuthFailVlanNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthFailVlanNotifEnable.setDescription("This object specifies whether the system produces the cpaeAuthFailVlanNotif. A 'false' value will prevent cpaeAuthFailVlanNotif from being generated by this system.")
_CpaeMacAuthBypass_ObjectIdentity = ObjectIdentity
cpaeMacAuthBypass = _CpaeMacAuthBypass_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8)
)
_CpaeMacAuthBypassReAuthTimeout_Type = Unsigned32
_CpaeMacAuthBypassReAuthTimeout_Object = MibScalar
cpaeMacAuthBypassReAuthTimeout = _CpaeMacAuthBypassReAuthTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 1),
    _CpaeMacAuthBypassReAuthTimeout_Type()
)
cpaeMacAuthBypassReAuthTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassReAuthTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassReAuthTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassReAuthTimeout.setDescription("Specifies the waiting time before reauthentication is triggered on all MAC Auth-bypass authenticated ports.")
_CpaeMacAuthBypassReAuthEnabled_Type = TruthValue
_CpaeMacAuthBypassReAuthEnabled_Object = MibScalar
cpaeMacAuthBypassReAuthEnabled = _CpaeMacAuthBypassReAuthEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 2),
    _CpaeMacAuthBypassReAuthEnabled_Type()
)
cpaeMacAuthBypassReAuthEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassReAuthEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassReAuthEnabled.setDescription("The reauthentication control for all MAC Auth-bypass ports. Setting this object to 'true' causes every MAC Auth-Bypass authenticated port to reauthenticate the device connecting to the port, after every period of time specified by the object cpaeMacAuthBypassReAuthTimeout. Setting this object to 'false' will disable the MAC Auth-Bypass global reauthentication.")


class _CpaeMacAuthBypassViolation_Type(Integer32):
    """Custom type cpaeMacAuthBypassViolation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("restrict", 1),
          ("shutdown", 2))
    )


_CpaeMacAuthBypassViolation_Type.__name__ = "Integer32"
_CpaeMacAuthBypassViolation_Object = MibScalar
cpaeMacAuthBypassViolation = _CpaeMacAuthBypassViolation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 3),
    _CpaeMacAuthBypassViolation_Type()
)
cpaeMacAuthBypassViolation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassViolation.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassViolation.setDescription("Specifies the action upon reception of a security violation event. restrict(1): Packets from MAC address of the device causing security violation will be dropped. shutdown(2): The port that causes security violation will be shutdown.")
_CpaeMacAuthBypassShutdownTimeout_Type = Unsigned32
_CpaeMacAuthBypassShutdownTimeout_Object = MibScalar
cpaeMacAuthBypassShutdownTimeout = _CpaeMacAuthBypassShutdownTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 4),
    _CpaeMacAuthBypassShutdownTimeout_Type()
)
cpaeMacAuthBypassShutdownTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassShutdownTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassShutdownTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassShutdownTimeout.setDescription("Specifies time before a port is auto-enabled after being shutdown due to a MAC Auth-bypass security violation.")
_CpaeMacAuthBypassAuthFailTimeout_Type = Unsigned32
_CpaeMacAuthBypassAuthFailTimeout_Object = MibScalar
cpaeMacAuthBypassAuthFailTimeout = _CpaeMacAuthBypassAuthFailTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 5),
    _CpaeMacAuthBypassAuthFailTimeout_Type()
)
cpaeMacAuthBypassAuthFailTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassAuthFailTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassAuthFailTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassAuthFailTimeout.setDescription("Specifies the time a MAC Auth-bypass unauthenticated port waits before trying the authentication process again.")
_CpaeMacAuthBypassPortTable_Object = MibTable
cpaeMacAuthBypassPortTable = _CpaeMacAuthBypassPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6)
)
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortTable.setDescription("A table of MAC Authentication Bypass (MAC Auth-Bypass) configuration and information for ports in the device.")
_CpaeMacAuthBypassPortEntry_Object = MibTableRow
cpaeMacAuthBypassPortEntry = _CpaeMacAuthBypassPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1)
)
cpaeMacAuthBypassPortEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortEntry.setDescription("An entry containing management information for MAC Auth-Bypass feature on a port.")
_CpaeMacAuthBypassPortEnabled_Type = TruthValue
_CpaeMacAuthBypassPortEnabled_Object = MibTableColumn
cpaeMacAuthBypassPortEnabled = _CpaeMacAuthBypassPortEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 1),
    _CpaeMacAuthBypassPortEnabled_Type()
)
cpaeMacAuthBypassPortEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortEnabled.setDescription("Specifies whether MAC Auth-Bypass is enabled on the port.")
_CpaeMacAuthBypassPortInitialize_Type = TruthValue
_CpaeMacAuthBypassPortInitialize_Object = MibTableColumn
cpaeMacAuthBypassPortInitialize = _CpaeMacAuthBypassPortInitialize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 2),
    _CpaeMacAuthBypassPortInitialize_Type()
)
cpaeMacAuthBypassPortInitialize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortInitialize.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortInitialize.setDescription("The initialization control for this port. Setting this object to 'true' causes the MAC Auth-bypass state machine to be initialized on the port. Setting this object to 'false' has no effect. This object always returns 'false' when it is read.")
_CpaeMacAuthBypassPortReAuth_Type = TruthValue
_CpaeMacAuthBypassPortReAuth_Object = MibTableColumn
cpaeMacAuthBypassPortReAuth = _CpaeMacAuthBypassPortReAuth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 3),
    _CpaeMacAuthBypassPortReAuth_Type()
)
cpaeMacAuthBypassPortReAuth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortReAuth.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortReAuth.setDescription("The reauthentication control for this port. Setting this object to 'true' causes the MAC address of the device connecting to the port to be reauthenticated. Setting this object to 'false' has no effect. This object always returns 'false' when it is read.")
_CpaeMacAuthBypassPortMacAddress_Type = MacAddress
_CpaeMacAuthBypassPortMacAddress_Object = MibTableColumn
cpaeMacAuthBypassPortMacAddress = _CpaeMacAuthBypassPortMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 4),
    _CpaeMacAuthBypassPortMacAddress_Type()
)
cpaeMacAuthBypassPortMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortMacAddress.setDescription("Indicates the MAC address of the device connecting to the port.")


class _CpaeMacAuthBypassPortAuthState_Type(Integer32):
    """Custom type cpaeMacAuthBypassPortAuthState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("waiting", 2),
          ("authenticating", 3),
          ("authenticated", 4),
          ("fail", 5),
          ("finished", 6),
          ("aaaFail", 7),
          ("ipAwaiting", 8),
          ("policyConfig", 9))
    )


_CpaeMacAuthBypassPortAuthState_Type.__name__ = "Integer32"
_CpaeMacAuthBypassPortAuthState_Object = MibTableColumn
cpaeMacAuthBypassPortAuthState = _CpaeMacAuthBypassPortAuthState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 5),
    _CpaeMacAuthBypassPortAuthState_Type()
)
cpaeMacAuthBypassPortAuthState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortAuthState.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortAuthState.setDescription("Indicates the current state of the MAC Auth-Bypass state machine. other(1) : An unknown state. waiting(2) : Waiting to receive the MAC address that needs to be authenticated. authenticating(3): In authentication process. authenticated(4) : MAC address of the device connecting to the port is authenticated. fail(5) : MAC Auth-bypass authentication failed. Port waits for a period of time before moving to the 'waiting' state, if there is no other authentication features available in the system. finished(6) : MAC Auth-bypass authentication failed. Port is authenticated by another authentication feature. aaaFail(7) : AAA server is not reachable after sending the authentication request or after the expiration of re-authentication timeout, with IAB (Inaccessible Authentication Bypass) enabled on the port. ipAwaiting(8) : Corresponding QoS/Security ACLs and other Vendor Specific Attributes are being configured on the port, after which IP address will be obtained via DHCP snooping or ARP inspection. policyConfig(9) : Policy Groups or downloaded ACLs are being configured on the port.")


class _CpaeMacAuthBypassPortTermAction_Type(Integer32):
    """Custom type cpaeMacAuthBypassPortTermAction based on Integer32"""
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
          ("init", 2),
          ("reauth", 3))
    )


_CpaeMacAuthBypassPortTermAction_Type.__name__ = "Integer32"
_CpaeMacAuthBypassPortTermAction_Object = MibTableColumn
cpaeMacAuthBypassPortTermAction = _CpaeMacAuthBypassPortTermAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 6),
    _CpaeMacAuthBypassPortTermAction_Type()
)
cpaeMacAuthBypassPortTermAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortTermAction.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortTermAction.setDescription("Indicates the termination action received from RADIUS server that will be applied on the port when the current session timeout expired. other : none of the following. init : current session will be terminated and a new authentication process will be initiated. reauth: reauthentication will be applied without terminating the current session.")
_CpaeMacAuthBypassSessionTimeLeft_Type = Unsigned32
_CpaeMacAuthBypassSessionTimeLeft_Object = MibTableColumn
cpaeMacAuthBypassSessionTimeLeft = _CpaeMacAuthBypassSessionTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 7),
    _CpaeMacAuthBypassSessionTimeLeft_Type()
)
cpaeMacAuthBypassSessionTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassSessionTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassSessionTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassSessionTimeLeft.setDescription("Indicates the leftover time of the current MAC Auth-Bypass session on this port.")


class _CpaeMacAuthBypassPortAuthMethod_Type(Integer32):
    """Custom type cpaeMacAuthBypassPortAuthMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("radius", 1),
          ("eap", 2))
    )


_CpaeMacAuthBypassPortAuthMethod_Type.__name__ = "Integer32"
_CpaeMacAuthBypassPortAuthMethod_Object = MibTableColumn
cpaeMacAuthBypassPortAuthMethod = _CpaeMacAuthBypassPortAuthMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 8),
    _CpaeMacAuthBypassPortAuthMethod_Type()
)
cpaeMacAuthBypassPortAuthMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortAuthMethod.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortAuthMethod.setDescription("Specifies the authentication method used by MAC Authentication Bypass. radius(1) : communication with authentication server is performed via RADIUS messages. eap(2) : communication with authentication server is performed via EAP messages.")
_CpaeMacAuthBypassPortSessionId_Type = SnmpAdminString
_CpaeMacAuthBypassPortSessionId_Object = MibTableColumn
cpaeMacAuthBypassPortSessionId = _CpaeMacAuthBypassPortSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 9),
    _CpaeMacAuthBypassPortSessionId_Type()
)
cpaeMacAuthBypassPortSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortSessionId.setDescription("Indicates the session ID of the MAC Auth-Bypass Audit session on the port. A zero length string will be returned for this object if value of the corresponding instance of cpaeMacAuthBypassPortEnabled is 'false'.")
_CpaeMacAuthBypassPortUrlRedirect_Type = SnmpAdminString
_CpaeMacAuthBypassPortUrlRedirect_Object = MibTableColumn
cpaeMacAuthBypassPortUrlRedirect = _CpaeMacAuthBypassPortUrlRedirect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 10),
    _CpaeMacAuthBypassPortUrlRedirect_Type()
)
cpaeMacAuthBypassPortUrlRedirect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortUrlRedirect.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortUrlRedirect.setDescription("Indicates the URL of an Audit server, provided by AAA server, to which a MAC auth-Bypass host will be redirected to when an Audit session starts off. A zero-length string indicates that the audit process will be performed via port scan instead, or value of the corresponding instance of cpaeMacAuthBypassPortEnabled is 'false'.")


class _CpaeMacAuthBypassPortPostureTok_Type(CnnEouPostureTokenString):
    """Custom type cpaeMacAuthBypassPortPostureTok based on CnnEouPostureTokenString"""
    subtypeSpec = CnnEouPostureTokenString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpaeMacAuthBypassPortPostureTok_Type.__name__ = "CnnEouPostureTokenString"
_CpaeMacAuthBypassPortPostureTok_Object = MibTableColumn
cpaeMacAuthBypassPortPostureTok = _CpaeMacAuthBypassPortPostureTok_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 6, 1, 11),
    _CpaeMacAuthBypassPortPostureTok_Type()
)
cpaeMacAuthBypassPortPostureTok.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortPostureTok.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortPostureTok.setDescription("Indicates the Posture Token assigned to the MAC Auth-Bypass host connected to this port. A zero length string will be returned for this object if value of the corresponding instance of cpaeMacAuthBypassPortEnabled is 'false'.")
_CpaeMacAuthBypassAcctEnable_Type = TruthValue
_CpaeMacAuthBypassAcctEnable_Object = MibScalar
cpaeMacAuthBypassAcctEnable = _CpaeMacAuthBypassAcctEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 7),
    _CpaeMacAuthBypassAcctEnable_Type()
)
cpaeMacAuthBypassAcctEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassAcctEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassAcctEnable.setDescription("Specifies if accounting is enabled for Mac Authentication Bypass feature on this device.")
_CpaeMabCriticalRecoveryDelay_Type = Unsigned32
_CpaeMabCriticalRecoveryDelay_Object = MibScalar
cpaeMabCriticalRecoveryDelay = _CpaeMabCriticalRecoveryDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 8),
    _CpaeMabCriticalRecoveryDelay_Type()
)
cpaeMabCriticalRecoveryDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMabCriticalRecoveryDelay.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMabCriticalRecoveryDelay.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    cpaeMabCriticalRecoveryDelay.setDescription("This object specifies the critical recovery delay time for Mac Authentication Bypass in the system. A value of zero indicates that critical recovery delay for MAC Authentication Bypass is disabled.")
_CpaeMabPortIpDevTrackConfTable_Object = MibTable
cpaeMabPortIpDevTrackConfTable = _CpaeMabPortIpDevTrackConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 9)
)
if mibBuilder.loadTexts:
    cpaeMabPortIpDevTrackConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMabPortIpDevTrackConfTable.setDescription("A table of IP Device Tracking configuration for MAC Auth-Bypass interfaces in the system.")
_CpaeMabPortIpDevTrackConfEntry_Object = MibTableRow
cpaeMabPortIpDevTrackConfEntry = _CpaeMabPortIpDevTrackConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 9, 1)
)
cpaeMabPortIpDevTrackConfEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    cpaeMabPortIpDevTrackConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMabPortIpDevTrackConfEntry.setDescription("An entry of MAC Auth-Bypass configuration for IP Device Tracking on an MAC Auth-Bypass capable interface.")
_CpaeMabPortIpDevTrackEnabled_Type = TruthValue
_CpaeMabPortIpDevTrackEnabled_Object = MibTableColumn
cpaeMabPortIpDevTrackEnabled = _CpaeMabPortIpDevTrackEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 8, 9, 1, 1),
    _CpaeMabPortIpDevTrackEnabled_Type()
)
cpaeMabPortIpDevTrackEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeMabPortIpDevTrackEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMabPortIpDevTrackEnabled.setDescription("Specifies whether IP Device Tracking is enabled or not on this port for the corresponding MAC Auth-bypass authenticated host.")
_CpaeWebAuth_ObjectIdentity = ObjectIdentity
cpaeWebAuth = _CpaeWebAuth_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9)
)
_CpaeWebAuthEnabled_Type = TruthValue
_CpaeWebAuthEnabled_Object = MibScalar
cpaeWebAuthEnabled = _CpaeWebAuthEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 1),
    _CpaeWebAuthEnabled_Type()
)
cpaeWebAuthEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthEnabled.setDescription("Specifies whether Web Proxy Authentication is enabled in the system.")
_CpaeWebAuthSessionPeriod_Type = Unsigned32
_CpaeWebAuthSessionPeriod_Object = MibScalar
cpaeWebAuthSessionPeriod = _CpaeWebAuthSessionPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 2),
    _CpaeWebAuthSessionPeriod_Type()
)
cpaeWebAuthSessionPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthSessionPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthSessionPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeWebAuthSessionPeriod.setDescription("Specifies the Web Proxy Authentication session period for the system. Session period is the time after which an Web Proxy Authenticated session is terminated.")
_CpaeWebAuthLoginPage_Type = CiscoURLString
_CpaeWebAuthLoginPage_Object = MibScalar
cpaeWebAuthLoginPage = _CpaeWebAuthLoginPage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 3),
    _CpaeWebAuthLoginPage_Type()
)
cpaeWebAuthLoginPage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthLoginPage.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthLoginPage.setDescription("Specifies the customized login page for Web Proxy Authentication, in the format of an URL. A customized login page is required to support the same input fields as the default login page for users to input credentials. If this object contains a zero length string, the default login page will be used.")
_CpaeWebAuthLoginFailedPage_Type = CiscoURLString
_CpaeWebAuthLoginFailedPage_Object = MibScalar
cpaeWebAuthLoginFailedPage = _CpaeWebAuthLoginFailedPage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 4),
    _CpaeWebAuthLoginFailedPage_Type()
)
cpaeWebAuthLoginFailedPage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthLoginFailedPage.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthLoginFailedPage.setDescription("Specifies the customized login-failed page for Web Proxy Authentication, in the format of an URL. Login-failed page is sent back to the client upon an authentication failure. A login-failed page requires to have all the input fields of the login page, in addition to the authentication failure information. If this object contains a zero length string, the default login-failed page will be used.")
_CpaeWebAuthQuietPeriod_Type = Unsigned32
_CpaeWebAuthQuietPeriod_Object = MibScalar
cpaeWebAuthQuietPeriod = _CpaeWebAuthQuietPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 5),
    _CpaeWebAuthQuietPeriod_Type()
)
cpaeWebAuthQuietPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthQuietPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthQuietPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeWebAuthQuietPeriod.setDescription("Specifies the time a Web Proxy Authentication state machine will be held in 'blackListed' state after maximum authentication attempts.")
_CpaeWebAuthMaxRetries_Type = Unsigned32
_CpaeWebAuthMaxRetries_Object = MibScalar
cpaeWebAuthMaxRetries = _CpaeWebAuthMaxRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 6),
    _CpaeWebAuthMaxRetries_Type()
)
cpaeWebAuthMaxRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthMaxRetries.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthMaxRetries.setDescription("Specifies the maximum number of unsuccessful login attempts a user is allowed to make.")
_CpaeWebAuthPortTable_Object = MibTable
cpaeWebAuthPortTable = _CpaeWebAuthPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 7)
)
if mibBuilder.loadTexts:
    cpaeWebAuthPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthPortTable.setDescription("A table of Web Proxy Authentication configuration and information for the feature capable ports in the device.")
_CpaeWebAuthPortEntry_Object = MibTableRow
cpaeWebAuthPortEntry = _CpaeWebAuthPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 7, 1)
)
cpaeWebAuthPortEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    cpaeWebAuthPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthPortEntry.setDescription("An entry containing management information for Web Proxy Authentication feature on a port.")
_CpaeWebAuthPortEnabled_Type = TruthValue
_CpaeWebAuthPortEnabled_Object = MibTableColumn
cpaeWebAuthPortEnabled = _CpaeWebAuthPortEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 7, 1, 1),
    _CpaeWebAuthPortEnabled_Type()
)
cpaeWebAuthPortEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthPortEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthPortEnabled.setDescription("Specifies whether Web Proxy Authentication is enabled on the port.")
_CpaeWebAuthPortInitialize_Type = TruthValue
_CpaeWebAuthPortInitialize_Object = MibTableColumn
cpaeWebAuthPortInitialize = _CpaeWebAuthPortInitialize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 7, 1, 2),
    _CpaeWebAuthPortInitialize_Type()
)
cpaeWebAuthPortInitialize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthPortInitialize.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthPortInitialize.setDescription("The initialization control for this port. Setting this object to 'true' causes Web Proxy Authentication state machine to be initialized for all the hosts connecting to the port. Setting this object to 'false' has no effect. This object always returns 'false' when it is read.")
_CpaeWebAuthPortAaaFailPolicy_Type = CpgPolicyNameOrEmpty
_CpaeWebAuthPortAaaFailPolicy_Object = MibTableColumn
cpaeWebAuthPortAaaFailPolicy = _CpaeWebAuthPortAaaFailPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 7, 1, 3),
    _CpaeWebAuthPortAaaFailPolicy_Type()
)
cpaeWebAuthPortAaaFailPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthPortAaaFailPolicy.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthPortAaaFailPolicy.setDescription("Specifies the policy name to be applied on the port when the corresponding cpaeWebAuthHostState is 'aaaFail'. The specified policy name must either be an existing entry in cpgPolicyTable defined in CISCO-POLICY-GROUP-MIB, or an empty string which indicates that there will be no policy name applied on the port when the corresponding cpaeWebAuthHostState is 'aaaFail'.")
_CpaeWebAuthPortIpDevTrackEnabled_Type = TruthValue
_CpaeWebAuthPortIpDevTrackEnabled_Object = MibTableColumn
cpaeWebAuthPortIpDevTrackEnabled = _CpaeWebAuthPortIpDevTrackEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 7, 1, 4),
    _CpaeWebAuthPortIpDevTrackEnabled_Type()
)
cpaeWebAuthPortIpDevTrackEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthPortIpDevTrackEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthPortIpDevTrackEnabled.setDescription("Specifies whether IP Device Tracking is enabled or not on this port for the corresponding Web Proxy authenticated host.")
_CpaeWebAuthHostTable_Object = MibTable
cpaeWebAuthHostTable = _CpaeWebAuthHostTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 8)
)
if mibBuilder.loadTexts:
    cpaeWebAuthHostTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthHostTable.setDescription("A table of Web Proxy Authentication information for hosts currently managed by the feature. An entry is added to the table when a host is detected and Web Proxy Authentication state machine is initiated for the host.")
_CpaeWebAuthHostEntry_Object = MibTableRow
cpaeWebAuthHostEntry = _CpaeWebAuthHostEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 8, 1)
)
cpaeWebAuthHostEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
    (0, "CISCO-PAE-MIB", "cpaeWebAuthHostAddrType"),
    (0, "CISCO-PAE-MIB", "cpaeWebAuthHostAddress"),
)
if mibBuilder.loadTexts:
    cpaeWebAuthHostEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthHostEntry.setDescription("An entry containing management information for Web Proxy Authentication feature on a host.")
_CpaeWebAuthHostAddrType_Type = InetAddressType
_CpaeWebAuthHostAddrType_Object = MibTableColumn
cpaeWebAuthHostAddrType = _CpaeWebAuthHostAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 8, 1, 1),
    _CpaeWebAuthHostAddrType_Type()
)
cpaeWebAuthHostAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpaeWebAuthHostAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthHostAddrType.setDescription("Indicates the Internet address type for the host.")


class _CpaeWebAuthHostAddress_Type(InetAddress):
    """Custom type cpaeWebAuthHostAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CpaeWebAuthHostAddress_Type.__name__ = "InetAddress"
_CpaeWebAuthHostAddress_Object = MibTableColumn
cpaeWebAuthHostAddress = _CpaeWebAuthHostAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 8, 1, 2),
    _CpaeWebAuthHostAddress_Type()
)
cpaeWebAuthHostAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpaeWebAuthHostAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthHostAddress.setDescription("Indicates the Internet address for the host. The type of this address is determined by the value of cpaeWebAuthHostAddrType.")
_CpaeWebAuthAaaSessionPeriod_Type = Unsigned32
_CpaeWebAuthAaaSessionPeriod_Object = MibTableColumn
cpaeWebAuthAaaSessionPeriod = _CpaeWebAuthAaaSessionPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 8, 1, 3),
    _CpaeWebAuthAaaSessionPeriod_Type()
)
cpaeWebAuthAaaSessionPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeWebAuthAaaSessionPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthAaaSessionPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeWebAuthAaaSessionPeriod.setDescription("Indicates the session period for a Web Proxy Authenticated session on this host, supplied by the AAA server. If value of this object is none zero, it will take precedence over the period specified by cpaeWebAuthPortSessionPeriod.")
_CpaeWebAuthHostSessionTimeLeft_Type = Unsigned32
_CpaeWebAuthHostSessionTimeLeft_Object = MibTableColumn
cpaeWebAuthHostSessionTimeLeft = _CpaeWebAuthHostSessionTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 8, 1, 4),
    _CpaeWebAuthHostSessionTimeLeft_Type()
)
cpaeWebAuthHostSessionTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeWebAuthHostSessionTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthHostSessionTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeWebAuthHostSessionTimeLeft.setDescription("Indicates the leftover time of the current Web Proxy Authenticated session for this host.")


class _CpaeWebAuthHostState_Type(Integer32):
    """Custom type cpaeWebAuthHostState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("initialize", 1),
          ("connecting", 2),
          ("authenticating", 3),
          ("authenticated", 4),
          ("authFailed", 5),
          ("parseError", 6),
          ("sessionTimeout", 7),
          ("blackListed", 8),
          ("aaaFail", 9))
    )


_CpaeWebAuthHostState_Type.__name__ = "Integer32"
_CpaeWebAuthHostState_Object = MibTableColumn
cpaeWebAuthHostState = _CpaeWebAuthHostState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 8, 1, 5),
    _CpaeWebAuthHostState_Type()
)
cpaeWebAuthHostState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeWebAuthHostState.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthHostState.setDescription("Indicates the current state of the Web Proxy Authentication state machine. initialize : Initial state of the Web Proxy Authentication state machine. connecting : Login page is sent to the client, waiting for response from the client. authenticating: Credentials are extracted from client's response and authenticating with the AAA server. authenticated : Web Proxy Authentication succeeded. Session timer is started, policies are applied, and success page is sent back to client. authFailed : Web Proxy Authentication failed. Login page is resent with authentication failure information embedded, if retry count has not exceeded the maximum number of retry attempts. Otherwise, move to 'blackListed' state. parseError : Failed to extract user's credentials from the client's response. sessionTimeout: Session timer expired, user's policies are removed, state machine will moves to 'initialize' state after that. blackListed : Web Proxy Authentication retry count has exceeded the maximum number of retry attempts. Only setting the state machine to 'initialize' will take it out of this state. aaaFail : AAA server is not reachable after sending the authentication request, or after host has been in 'blackListed' state for the period of time specified by cpaeWebAuthQuietPeriod, with IAB (Inaccessible Authentication Bypass) enabled on the corresponding port connected to the host.")
_CpaeWebAuthHostInitialize_Type = TruthValue
_CpaeWebAuthHostInitialize_Object = MibTableColumn
cpaeWebAuthHostInitialize = _CpaeWebAuthHostInitialize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 8, 1, 6),
    _CpaeWebAuthHostInitialize_Type()
)
cpaeWebAuthHostInitialize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthHostInitialize.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthHostInitialize.setDescription("The initialization control for this host. Setting this object to 'true' causes Web Proxy Authentication state machine to be initialized for the host. Setting this object to 'false' has no effect. This object always returns 'false' when it is read.")
_CpaeWebAuthCriticalRecoveryDelay_Type = Unsigned32
_CpaeWebAuthCriticalRecoveryDelay_Object = MibScalar
cpaeWebAuthCriticalRecoveryDelay = _CpaeWebAuthCriticalRecoveryDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 9),
    _CpaeWebAuthCriticalRecoveryDelay_Type()
)
cpaeWebAuthCriticalRecoveryDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthCriticalRecoveryDelay.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthCriticalRecoveryDelay.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    cpaeWebAuthCriticalRecoveryDelay.setDescription("This object specifies the critical recovery delay time for Web Proxy Authentication in the system. A value of zero indicates that critical recovery delay for Web Proxy Authentication is disabled.")


class _CpaeWebAuthUnAuthStateTimeout_Type(Unsigned32):
    """Custom type cpaeWebAuthUnAuthStateTimeout based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpaeWebAuthUnAuthStateTimeout_Type.__name__ = "Unsigned32"
_CpaeWebAuthUnAuthStateTimeout_Object = MibScalar
cpaeWebAuthUnAuthStateTimeout = _CpaeWebAuthUnAuthStateTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 9, 10),
    _CpaeWebAuthUnAuthStateTimeout_Type()
)
cpaeWebAuthUnAuthStateTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeWebAuthUnAuthStateTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthUnAuthStateTimeout.setUnits("minutes")
if mibBuilder.loadTexts:
    cpaeWebAuthUnAuthStateTimeout.setDescription("The authentication timeout period for Web Proxy Authentication. Once a host enters 'initialize' state as indicated by its corresponding cpaeWebAuthHostState, such host will be removed if it can not be authenticated within the timeout period.")
_CpaeAuthConfigTable_Object = MibTable
cpaeAuthConfigTable = _CpaeAuthConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10)
)
if mibBuilder.loadTexts:
    cpaeAuthConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthConfigTable.setDescription("A table containing the configuration objects for the Authenticator PAE associated with each port. An entry appears in this table for each PAE port that may authenticate access to itself. This table contain additional objects for the dot1xAuthConfigTable.")
_CpaeAuthConfigEntry_Object = MibTableRow
cpaeAuthConfigEntry = _CpaeAuthConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10, 1)
)
if mibBuilder.loadTexts:
    cpaeAuthConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthConfigEntry.setDescription("An entry containing additional management information applicable to a particular Authenticator PAE.")
_CpaeAuthReAuthPeriodSrcAdmin_Type = ReAuthPeriodSource
_CpaeAuthReAuthPeriodSrcAdmin_Object = MibTableColumn
cpaeAuthReAuthPeriodSrcAdmin = _CpaeAuthReAuthPeriodSrcAdmin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10, 1, 1),
    _CpaeAuthReAuthPeriodSrcAdmin_Type()
)
cpaeAuthReAuthPeriodSrcAdmin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeAuthReAuthPeriodSrcAdmin.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthReAuthPeriodSrcAdmin.setDescription("Specifies the source of the reAuthPeriod constant to be used by the Reauthentication Timer state machine.")
_CpaeAuthReAuthPeriodSrcOper_Type = ReAuthPeriodSource
_CpaeAuthReAuthPeriodSrcOper_Object = MibTableColumn
cpaeAuthReAuthPeriodSrcOper = _CpaeAuthReAuthPeriodSrcOper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10, 1, 2),
    _CpaeAuthReAuthPeriodSrcOper_Type()
)
cpaeAuthReAuthPeriodSrcOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeAuthReAuthPeriodSrcOper.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthReAuthPeriodSrcOper.setDescription("Indicates the source of the reAuthPeriod constant currently in use by the Reauthentication Timer state machine.")
_CpaeAuthReAuthPeriodOper_Type = Unsigned32
_CpaeAuthReAuthPeriodOper_Object = MibTableColumn
cpaeAuthReAuthPeriodOper = _CpaeAuthReAuthPeriodOper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10, 1, 3),
    _CpaeAuthReAuthPeriodOper_Type()
)
cpaeAuthReAuthPeriodOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeAuthReAuthPeriodOper.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthReAuthPeriodOper.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeAuthReAuthPeriodOper.setDescription("Indicates the operational reauthentication period for this port.")
_CpaeAuthTimeToNextReAuth_Type = Unsigned32
_CpaeAuthTimeToNextReAuth_Object = MibTableColumn
cpaeAuthTimeToNextReAuth = _CpaeAuthTimeToNextReAuth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10, 1, 4),
    _CpaeAuthTimeToNextReAuth_Type()
)
cpaeAuthTimeToNextReAuth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeAuthTimeToNextReAuth.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthTimeToNextReAuth.setUnits("seconds")
if mibBuilder.loadTexts:
    cpaeAuthTimeToNextReAuth.setDescription("Indicates the leftover time of the current session for this port.")


class _CpaeAuthReAuthAction_Type(Integer32):
    """Custom type cpaeAuthReAuthAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("terminate", 1),
          ("reAuth", 2),
          ("noReAuth", 3))
    )


_CpaeAuthReAuthAction_Type.__name__ = "Integer32"
_CpaeAuthReAuthAction_Object = MibTableColumn
cpaeAuthReAuthAction = _CpaeAuthReAuthAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10, 1, 5),
    _CpaeAuthReAuthAction_Type()
)
cpaeAuthReAuthAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeAuthReAuthAction.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthReAuthAction.setDescription("Indicates the reauthentication action for this port. terminate: Session will be terminated, with the corresponding Authenticator PAE state machine transits to 'disconnected'. reAuth : The port will be reauthenticated. noReAuth : The port will not be reauthenticated.")
_CpaeAuthReAuthMax_Type = Unsigned32
_CpaeAuthReAuthMax_Object = MibTableColumn
cpaeAuthReAuthMax = _CpaeAuthReAuthMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10, 1, 6),
    _CpaeAuthReAuthMax_Type()
)
cpaeAuthReAuthMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeAuthReAuthMax.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthReAuthMax.setReference("IEEE Std 802.1X-2004, 8.2.4.1.2, reAuthMax")
if mibBuilder.loadTexts:
    cpaeAuthReAuthMax.setDescription("This object specifies the number of reauthentication attempts that are permitted before the port becomes unauthorized. The value of this object is used as the reAuthMax constant by the Authenticator PAE state machine.")
_CpaeAuthIabEnabled_Type = TruthValue
_CpaeAuthIabEnabled_Object = MibTableColumn
cpaeAuthIabEnabled = _CpaeAuthIabEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10, 1, 7),
    _CpaeAuthIabEnabled_Type()
)
cpaeAuthIabEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeAuthIabEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthIabEnabled.setDescription("Specifies whether the PAE port is declared as Inaccessible Authentication Bypass (IAB). IAB ports will be granted network access via the administrative configured VLAN if it failed to connect to the Authentication server. The only way to bring an IAB port back to the Backend Authentication state machine is through setting dot1xPaePortInitialize in the corresponding entry in dot1xPaePortTable to 'true'. 802.1x reauthentication will be temporary disabled on an authenticated IAB port if the connection to the Authentication server is broken, and enable again when the connection is resumed.")
_CpaeAuthPaeState_Type = CpaeAuthState
_CpaeAuthPaeState_Object = MibTableColumn
cpaeAuthPaeState = _CpaeAuthPaeState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 10, 1, 8),
    _CpaeAuthPaeState_Type()
)
cpaeAuthPaeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeAuthPaeState.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthPaeState.setDescription("Indicates the current value of the Authenticator PAE state machine on the port.")
_CpaeHostInfoTable_Object = MibTable
cpaeHostInfoTable = _CpaeHostInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11)
)
if mibBuilder.loadTexts:
    cpaeHostInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostInfoTable.setDescription("A table containing 802.1x authentication information for hosts connecting to PAE ports in the system.")
_CpaeHostInfoEntry_Object = MibTableRow
cpaeHostInfoEntry = _CpaeHostInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1)
)
cpaeHostInfoEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
    (0, "CISCO-PAE-MIB", "cpaeHostInfoHostIndex"),
)
if mibBuilder.loadTexts:
    cpaeHostInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostInfoEntry.setDescription("An entry appears in the table for each 802.1x capable host connecting to an PAE port, providing its authentication information.")
_CpaeHostInfoHostIndex_Type = Unsigned32
_CpaeHostInfoHostIndex_Object = MibTableColumn
cpaeHostInfoHostIndex = _CpaeHostInfoHostIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 1),
    _CpaeHostInfoHostIndex_Type()
)
cpaeHostInfoHostIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpaeHostInfoHostIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostInfoHostIndex.setDescription("An arbitrary index assigned by the agent to identify the host.")
_CpaeHostInfoMacAddress_Type = MacAddress
_CpaeHostInfoMacAddress_Object = MibTableColumn
cpaeHostInfoMacAddress = _CpaeHostInfoMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 2),
    _CpaeHostInfoMacAddress_Type()
)
cpaeHostInfoMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostInfoMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostInfoMacAddress.setDescription("Indicates the Mac Address of the host.")
_CpaeHostInfoPostureToken_Type = CnnEouPostureToken
_CpaeHostInfoPostureToken_Object = MibTableColumn
cpaeHostInfoPostureToken = _CpaeHostInfoPostureToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 3),
    _CpaeHostInfoPostureToken_Type()
)
cpaeHostInfoPostureToken.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostInfoPostureToken.setStatus("obsolete")
if mibBuilder.loadTexts:
    cpaeHostInfoPostureToken.setDescription("Indicates the posture token assigned to the host. This object has been obsoleted and replaced by cpaeHostPostureTokenStr.")
_CpaeHostInfoUserName_Type = SnmpAdminString
_CpaeHostInfoUserName_Object = MibTableColumn
cpaeHostInfoUserName = _CpaeHostInfoUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 4),
    _CpaeHostInfoUserName_Type()
)
cpaeHostInfoUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostInfoUserName.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostInfoUserName.setDescription("Indicates the name of the authenticated user on the host.")
_CpaeHostInfoAddrType_Type = InetAddressType
_CpaeHostInfoAddrType_Object = MibTableColumn
cpaeHostInfoAddrType = _CpaeHostInfoAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 5),
    _CpaeHostInfoAddrType_Type()
)
cpaeHostInfoAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostInfoAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostInfoAddrType.setDescription("Indicates the type of Internet address of the host.")
_CpaeHostInfoAddr_Type = InetAddress
_CpaeHostInfoAddr_Object = MibTableColumn
cpaeHostInfoAddr = _CpaeHostInfoAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 6),
    _CpaeHostInfoAddr_Type()
)
cpaeHostInfoAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostInfoAddr.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostInfoAddr.setDescription("Indicates the Internet address of the host. The type of this address is determined by the value of cpaeHostInfoAddrType object.")
_CpaeHostPostureTokenStr_Type = CnnEouPostureTokenString
_CpaeHostPostureTokenStr_Object = MibTableColumn
cpaeHostPostureTokenStr = _CpaeHostPostureTokenStr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 7),
    _CpaeHostPostureTokenStr_Type()
)
cpaeHostPostureTokenStr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostPostureTokenStr.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostPostureTokenStr.setDescription("Indicates the posture token assigned to the host.")
_CpaeHostUrlRedirection_Type = SnmpAdminString
_CpaeHostUrlRedirection_Object = MibTableColumn
cpaeHostUrlRedirection = _CpaeHostUrlRedirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 8),
    _CpaeHostUrlRedirection_Type()
)
cpaeHostUrlRedirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostUrlRedirection.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostUrlRedirection.setDescription("Indicates the URL-redirection assigned for this host by AAA server.")
_CpaeHostAuthPaeState_Type = CpaeAuthState
_CpaeHostAuthPaeState_Object = MibTableColumn
cpaeHostAuthPaeState = _CpaeHostAuthPaeState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 9),
    _CpaeHostAuthPaeState_Type()
)
cpaeHostAuthPaeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostAuthPaeState.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostAuthPaeState.setReference("802.1X-2001 9.4.1, Authenticator PAE state, 802.1X-2004 9.4.1, Authenticator PAE state")
if mibBuilder.loadTexts:
    cpaeHostAuthPaeState.setDescription("Indicates the current value of the Authenticator PAE state machine for the host.")


class _CpaeHostBackendState_Type(Integer32):
    """Custom type cpaeHostBackendState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("request", 1),
          ("response", 2),
          ("success", 3),
          ("fail", 4),
          ("timeout", 5),
          ("idle", 6),
          ("initialize", 7),
          ("ignore", 8))
    )


_CpaeHostBackendState_Type.__name__ = "Integer32"
_CpaeHostBackendState_Object = MibTableColumn
cpaeHostBackendState = _CpaeHostBackendState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 10),
    _CpaeHostBackendState_Type()
)
cpaeHostBackendState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostBackendState.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostBackendState.setReference("802.1X-2001 9.4.1, Backend Authentication state, 802.1X-2004 9.4.1, Backend Authentication state.")
if mibBuilder.loadTexts:
    cpaeHostBackendState.setDescription("Indicates the current state of the Backend Authentication state machine of the host.")


class _CpaeHostSessionId_Type(OctetString):
    """Custom type cpaeHostSessionId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CpaeHostSessionId_Type.__name__ = "OctetString"
_CpaeHostSessionId_Object = MibTableColumn
cpaeHostSessionId = _CpaeHostSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 11, 1, 11),
    _CpaeHostSessionId_Type()
)
cpaeHostSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeHostSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostSessionId.setDescription("A unique identifier of the 802.1x session.")
_CpaePortEapolTestLimits_Type = Unsigned32
_CpaePortEapolTestLimits_Object = MibScalar
cpaePortEapolTestLimits = _CpaePortEapolTestLimits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 12),
    _CpaePortEapolTestLimits_Type()
)
cpaePortEapolTestLimits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaePortEapolTestLimits.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortEapolTestLimits.setDescription("Indicates the maximum number of entries allowed in cpaePortEapolTestTable.")
_CpaePortEapolTestTable_Object = MibTable
cpaePortEapolTestTable = _CpaePortEapolTestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 13)
)
if mibBuilder.loadTexts:
    cpaePortEapolTestTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortEapolTestTable.setDescription("A table for testing EAPOL (Extensible Authentication Protocol Over LAN) capable information of hosts connecting to PAE ports in the device.")
_CpaePortEapolTestEntry_Object = MibTableRow
cpaePortEapolTestEntry = _CpaePortEapolTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 13, 1)
)
cpaePortEapolTestEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    cpaePortEapolTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortEapolTestEntry.setDescription("An entry containing EAPOL capable information for hosts connecting to a PAE port.")


class _CpaePortEapolTestResult_Type(Integer32):
    """Custom type cpaePortEapolTestResult based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inProgress", 1),
          ("notCapable", 2),
          ("capable", 3))
    )


_CpaePortEapolTestResult_Type.__name__ = "Integer32"
_CpaePortEapolTestResult_Object = MibTableColumn
cpaePortEapolTestResult = _CpaePortEapolTestResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 13, 1, 1),
    _CpaePortEapolTestResult_Type()
)
cpaePortEapolTestResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaePortEapolTestResult.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortEapolTestResult.setDescription("Indicates the test result of whether there is EAPOL supporting host connecting to the port. inProgress: the test is in progress. notCapable: there is no EAPOL supporting host connecting to the port. capable : there is EAPOL supporting host connecting to the port.")
_CpaePortEapolTestStatus_Type = RowStatus
_CpaePortEapolTestStatus_Object = MibTableColumn
cpaePortEapolTestStatus = _CpaePortEapolTestStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 13, 1, 2),
    _CpaePortEapolTestStatus_Type()
)
cpaePortEapolTestStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpaePortEapolTestStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortEapolTestStatus.setDescription("This object is used to manage the creation, and deletion of rows in the table. An entry can be created by setting the instance value of this object to 'createAndGo', and deleted by setting the instance value of this object to 'destroy'.")
_CpaeCriticalConfig_ObjectIdentity = ObjectIdentity
cpaeCriticalConfig = _CpaeCriticalConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 14)
)
_CpaeCriticalEapolEnabled_Type = TruthValue
_CpaeCriticalEapolEnabled_Object = MibScalar
cpaeCriticalEapolEnabled = _CpaeCriticalEapolEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 14, 1),
    _CpaeCriticalEapolEnabled_Type()
)
cpaeCriticalEapolEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeCriticalEapolEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaeCriticalEapolEnabled.setDescription("Specifies if the device will send an EAPOL-Success message on successful Critical Authentication for a supplicant.")
_CpaeCriticalRecoveryDelay_Type = Unsigned32
_CpaeCriticalRecoveryDelay_Object = MibScalar
cpaeCriticalRecoveryDelay = _CpaeCriticalRecoveryDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 14, 2),
    _CpaeCriticalRecoveryDelay_Type()
)
cpaeCriticalRecoveryDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeCriticalRecoveryDelay.setStatus("current")
if mibBuilder.loadTexts:
    cpaeCriticalRecoveryDelay.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    cpaeCriticalRecoveryDelay.setDescription("This object specifies the critical recovery delay time for 802.1x in the system. A value of zero indicates that Critical Authentication recovery delay for 802.1x is disabled.")
_CpaePortIpDevTrackConfigTable_Object = MibTable
cpaePortIpDevTrackConfigTable = _CpaePortIpDevTrackConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 15)
)
if mibBuilder.loadTexts:
    cpaePortIpDevTrackConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortIpDevTrackConfigTable.setDescription("A table of IP Device Tracking configuration for PAE ports in the system.")
_CpaePortIpDevTrackConfigEntry_Object = MibTableRow
cpaePortIpDevTrackConfigEntry = _CpaePortIpDevTrackConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 15, 1)
)
cpaePortIpDevTrackConfigEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    cpaePortIpDevTrackConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortIpDevTrackConfigEntry.setDescription("An entry of IP Device Tracking configuration on a PAE port.")
_CpaePortIpDevTrackEnabled_Type = TruthValue
_CpaePortIpDevTrackEnabled_Object = MibTableColumn
cpaePortIpDevTrackEnabled = _CpaePortIpDevTrackEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 15, 1, 1),
    _CpaePortIpDevTrackEnabled_Type()
)
cpaePortIpDevTrackEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaePortIpDevTrackEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortIpDevTrackEnabled.setDescription("Specifies if IP Device Tracking is enabled on this port for the corresponding 802.1x authenticated host.")


class _CpaeGlobalAuthFailMaxAttempts_Type(Unsigned32):
    """Custom type cpaeGlobalAuthFailMaxAttempts based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CpaeGlobalAuthFailMaxAttempts_Type.__name__ = "Unsigned32"
_CpaeGlobalAuthFailMaxAttempts_Object = MibScalar
cpaeGlobalAuthFailMaxAttempts = _CpaeGlobalAuthFailMaxAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 16),
    _CpaeGlobalAuthFailMaxAttempts_Type()
)
cpaeGlobalAuthFailMaxAttempts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeGlobalAuthFailMaxAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cpaeGlobalAuthFailMaxAttempts.setDescription("A global configuration to specify the maximum number of authentication attempts that should be made before a port is moved into its Auth-Fail VLAN.")


class _CpaeGlobalSecViolationAction_Type(Integer32):
    """Custom type cpaeGlobalSecViolationAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("restrict", 1),
          ("shutdown", 2))
    )


_CpaeGlobalSecViolationAction_Type.__name__ = "Integer32"
_CpaeGlobalSecViolationAction_Object = MibScalar
cpaeGlobalSecViolationAction = _CpaeGlobalSecViolationAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 17),
    _CpaeGlobalSecViolationAction_Type()
)
cpaeGlobalSecViolationAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeGlobalSecViolationAction.setStatus("current")
if mibBuilder.loadTexts:
    cpaeGlobalSecViolationAction.setDescription("A global configuration to specify the action that will be applied to a PAE port upon reception of a security violation event. restrict: Packets from MAC address of the device causing security violation will be dropped. shutdown: The port that causes security violation will be shutdown.")
_CpaeDot1xSuppToGuestVlanAllowed_Type = TruthValue
_CpaeDot1xSuppToGuestVlanAllowed_Object = MibScalar
cpaeDot1xSuppToGuestVlanAllowed = _CpaeDot1xSuppToGuestVlanAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 18),
    _CpaeDot1xSuppToGuestVlanAllowed_Type()
)
cpaeDot1xSuppToGuestVlanAllowed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeDot1xSuppToGuestVlanAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cpaeDot1xSuppToGuestVlanAllowed.setDescription("Specifies whether ports associated with 802.1x supplicants are allowed to move to Guest Vlan when they stop responding to EAPOL inquiries.")
_CpaeSupplicantObjects_ObjectIdentity = ObjectIdentity
cpaeSupplicantObjects = _CpaeSupplicantObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19)
)
_CpaeSuppPortTable_Object = MibTable
cpaeSuppPortTable = _CpaeSuppPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 1)
)
if mibBuilder.loadTexts:
    cpaeSuppPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppPortTable.setDescription("A list of objects providing information and configuration for the Supplicant PAE associated with each port. This table provides additional objects for the dot1xSuppConfigTable.")
_CpaeSuppPortEntry_Object = MibTableRow
cpaeSuppPortEntry = _CpaeSuppPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 1, 1)
)
cpaeSuppPortEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    cpaeSuppPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppPortEntry.setDescription("An entry containing supplicant configuration information for a particular PAE port.")
_CpaeSuppPortCredentialProfileName_Type = SnmpAdminString
_CpaeSuppPortCredentialProfileName_Object = MibTableColumn
cpaeSuppPortCredentialProfileName = _CpaeSuppPortCredentialProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 1, 1, 1),
    _CpaeSuppPortCredentialProfileName_Type()
)
cpaeSuppPortCredentialProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeSuppPortCredentialProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppPortCredentialProfileName.setDescription("Specifies the credentials profile of the Supplicant PAE. A zero length string for this object indicates that the Supplicant PAE does not have credential profile.")
_CpaeSuppPortEapProfileName_Type = SnmpAdminString
_CpaeSuppPortEapProfileName_Object = MibTableColumn
cpaeSuppPortEapProfileName = _CpaeSuppPortEapProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 1, 1, 2),
    _CpaeSuppPortEapProfileName_Type()
)
cpaeSuppPortEapProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpaeSuppPortEapProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppPortEapProfileName.setDescription("Specifies the EAP profile of the Supplicant PAE. A zero length string for this object indicates that the Supplicant PAE does not have EAP profile.")
_CpaeSuppHostInfoTable_Object = MibTable
cpaeSuppHostInfoTable = _CpaeSuppHostInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 2)
)
if mibBuilder.loadTexts:
    cpaeSuppHostInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppHostInfoTable.setDescription("A list of dot1x supplicants in the system.")
_CpaeSuppHostInfoEntry_Object = MibTableRow
cpaeSuppHostInfoEntry = _CpaeSuppHostInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 2, 1)
)
cpaeSuppHostInfoEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
    (0, "CISCO-PAE-MIB", "cpaeSuppHostInfoSuppIndex"),
)
if mibBuilder.loadTexts:
    cpaeSuppHostInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppHostInfoEntry.setDescription("An entry containing dot1x supplicant information for a supplicant on a particular PAE port in the system.")


class _CpaeSuppHostInfoSuppIndex_Type(Unsigned32):
    """Custom type cpaeSuppHostInfoSuppIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CpaeSuppHostInfoSuppIndex_Type.__name__ = "Unsigned32"
_CpaeSuppHostInfoSuppIndex_Object = MibTableColumn
cpaeSuppHostInfoSuppIndex = _CpaeSuppHostInfoSuppIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 2, 1, 1),
    _CpaeSuppHostInfoSuppIndex_Type()
)
cpaeSuppHostInfoSuppIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpaeSuppHostInfoSuppIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppHostInfoSuppIndex.setDescription("An arbitrary index assigned by the agent to identify the supplicant.")
_CpaeSuppHostAuthMacAddress_Type = MacAddress
_CpaeSuppHostAuthMacAddress_Object = MibTableColumn
cpaeSuppHostAuthMacAddress = _CpaeSuppHostAuthMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 2, 1, 2),
    _CpaeSuppHostAuthMacAddress_Type()
)
cpaeSuppHostAuthMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeSuppHostAuthMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppHostAuthMacAddress.setDescription("Indicates the MAC address of the authenticator, which authenticates the supplicant.")


class _CpaeSuppHostPaeState_Type(Integer32):
    """Custom type cpaeSuppHostPaeState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("disconnected", 1),
          ("logoff", 2),
          ("connecting", 3),
          ("authenticating", 4),
          ("authenticated", 5),
          ("acquired", 6),
          ("held", 7),
          ("restart", 8),
          ("sForceAuth", 9),
          ("sForceUnauth", 10))
    )


_CpaeSuppHostPaeState_Type.__name__ = "Integer32"
_CpaeSuppHostPaeState_Object = MibTableColumn
cpaeSuppHostPaeState = _CpaeSuppHostPaeState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 2, 1, 3),
    _CpaeSuppHostPaeState_Type()
)
cpaeSuppHostPaeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeSuppHostPaeState.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppHostPaeState.setReference("802.1X-2004 9.5.1, Supplicant PAE State")
if mibBuilder.loadTexts:
    cpaeSuppHostPaeState.setDescription("Indicates the current state of the Supplicant PAE State machine.")


class _CpaeSuppHostBackendState_Type(Integer32):
    """Custom type cpaeSuppHostBackendState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("initialize", 1),
          ("idle", 2),
          ("request", 3),
          ("response", 4),
          ("receive", 5),
          ("fail", 6),
          ("success", 7),
          ("timeout", 8))
    )


_CpaeSuppHostBackendState_Type.__name__ = "Integer32"
_CpaeSuppHostBackendState_Object = MibTableColumn
cpaeSuppHostBackendState = _CpaeSuppHostBackendState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 2, 1, 4),
    _CpaeSuppHostBackendState_Type()
)
cpaeSuppHostBackendState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeSuppHostBackendState.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppHostBackendState.setReference("802.1X-2004 9.5.1, Backend Supplicant state")
if mibBuilder.loadTexts:
    cpaeSuppHostBackendState.setDescription("Indicates the current state of the Supplicant Backend state machine.")
_CpaeSuppHostStatus_Type = PaeControlledPortStatus
_CpaeSuppHostStatus_Object = MibTableColumn
cpaeSuppHostStatus = _CpaeSuppHostStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 1, 19, 2, 1, 5),
    _CpaeSuppHostStatus_Type()
)
cpaeSuppHostStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpaeSuppHostStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppHostStatus.setReference("802.1X-2004 9.5.1, SuppControlledPortStatus")
if mibBuilder.loadTexts:
    cpaeSuppHostStatus.setDescription("Indicates the status of the supplicant.")
_CpaeMIBConformance_ObjectIdentity = ObjectIdentity
cpaeMIBConformance = _CpaeMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2)
)
_CpaeMIBCompliances_ObjectIdentity = ObjectIdentity
cpaeMIBCompliances = _CpaeMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1)
)
_CpaeMIBGroups_ObjectIdentity = ObjectIdentity
cpaeMIBGroups = _CpaeMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2)
)
dot1xPaePortEntry.registerAugmentions(
    ("CISCO-PAE-MIB",
     "cpaePortEntry")
)
cpaePortEntry.setIndexNames(*dot1xPaePortEntry.getIndexNames())
dot1xAuthConfigEntry.registerAugmentions(
    ("CISCO-PAE-MIB",
     "cpaeAuthConfigEntry")
)
cpaeAuthConfigEntry.setIndexNames(*dot1xAuthConfigEntry.getIndexNames())

# Managed Objects groups

cpaeMultipleHostGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 1)
)
cpaeMultipleHostGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeMultipleHost")
)
if mibBuilder.loadTexts:
    cpaeMultipleHostGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpaeMultipleHostGroup.setDescription("A collection of objects that provide the multiple host configuration information for a PAE port. These are additional to the IEEE Std 802.1x PAE MIB.")

cpaePortEntryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 2)
)
cpaePortEntryGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaePortMode")
)
if mibBuilder.loadTexts:
    cpaePortEntryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortEntryGroup.setDescription("A collection of objects that provides the port-mode configuration for a PAE port.")

cpaeGuestVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 3)
)
cpaeGuestVlanGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeGuestVlanId")
)
if mibBuilder.loadTexts:
    cpaeGuestVlanGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpaeGuestVlanGroup.setDescription("A collection of objects that provides the Guest Vlan configuration information for the system.")

cpaeGuestVlanGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 4)
)
cpaeGuestVlanGroup2.setObjects(
      *(("CISCO-PAE-MIB", "cpaeGuestVlanNumber"),
        ("CISCO-PAE-MIB", "cpaeInGuestVlan"))
)
if mibBuilder.loadTexts:
    cpaeGuestVlanGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpaeGuestVlanGroup2.setDescription("A collection of objects that provides the per-interface Guest Vlan configuration information for the system.")

cpaeShutdownTimeoutGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 5)
)
cpaeShutdownTimeoutGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeShutdownTimeout"),
        ("CISCO-PAE-MIB", "cpaeShutdownTimeoutEnabled"))
)
if mibBuilder.loadTexts:
    cpaeShutdownTimeoutGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeShutdownTimeoutGroup.setDescription("A collection of objects that provides the dot1x shutdown timeout configuration information for the system.")

cpaeRadiusConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 6)
)
cpaeRadiusConfigGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeRadiusAccountingEnabled")
)
if mibBuilder.loadTexts:
    cpaeRadiusConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeRadiusConfigGroup.setDescription("A collection of objects that provides the RADIUS configuration information for the system.")

cpaeUserGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 7)
)
cpaeUserGroupGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeUserGroupUserName"),
        ("CISCO-PAE-MIB", "cpaeUserGroupUserAddrType"),
        ("CISCO-PAE-MIB", "cpaeUserGroupUserAddr"),
        ("CISCO-PAE-MIB", "cpaeUserGroupUserInterface"),
        ("CISCO-PAE-MIB", "cpaeUserGroupUserVlan"))
)
if mibBuilder.loadTexts:
    cpaeUserGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeUserGroupGroup.setDescription("A collection of objects that provides the group manager information of authenticated users in the system.")

cpaeGuestVlanGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 8)
)
cpaeGuestVlanGroup3.setObjects(
    ("CISCO-PAE-MIB", "cpaeGuestVlanNumber")
)
if mibBuilder.loadTexts:
    cpaeGuestVlanGroup3.setStatus("current")
if mibBuilder.loadTexts:
    cpaeGuestVlanGroup3.setDescription("A collection of objects that provides the per-interface Guest Vlan configuration information for the system.")

cpaePortOperVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 9)
)
cpaePortOperVlanGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortOperVlan"),
        ("CISCO-PAE-MIB", "cpaePortOperVlanType"))
)
if mibBuilder.loadTexts:
    cpaePortOperVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortOperVlanGroup.setDescription("A collection of object(s) that provides the information about Operational Vlan for each PAE port.")

cpaePortAuthFailVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 10)
)
cpaePortAuthFailVlanGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortAuthFailVlan"),
        ("CISCO-PAE-MIB", "cpaeAuthFailUserName"))
)
if mibBuilder.loadTexts:
    cpaePortAuthFailVlanGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpaePortAuthFailVlanGroup.setDescription("A collection of object(s) that provides the Auth-Fail (Authentication Fail) Vlan configuration and Auth-Fail user information for the system.")

cpaeNoGuestVlanNotifEnableGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 11)
)
cpaeNoGuestVlanNotifEnableGrp.setObjects(
    ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifEnable")
)
if mibBuilder.loadTexts:
    cpaeNoGuestVlanNotifEnableGrp.setStatus("current")
if mibBuilder.loadTexts:
    cpaeNoGuestVlanNotifEnableGrp.setDescription("A collection of object(s) that provides control over Guest Vlan related notification(s).")

cpaeNoAuthFailVlanNotifEnableGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 12)
)
cpaeNoAuthFailVlanNotifEnableGrp.setObjects(
    ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifEnable")
)
if mibBuilder.loadTexts:
    cpaeNoAuthFailVlanNotifEnableGrp.setStatus("current")
if mibBuilder.loadTexts:
    cpaeNoAuthFailVlanNotifEnableGrp.setDescription("A collection of object(s) that provides control over Auth-Fail related notification(s).")

cpaeMacAuthBypassGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 15)
)
cpaeMacAuthBypassGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeMacAuthBypassReAuthTimeout"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassReAuthEnabled"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassViolation"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassShutdownTimeout"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassAuthFailTimeout"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortEnabled"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortInitialize"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortReAuth"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortMacAddress"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortAuthState"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassAcctEnable"))
)
if mibBuilder.loadTexts:
    cpaeMacAuthBypassGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassGroup.setDescription("A collection of object(s) that provides the MAC Auth-Bypass configuration and information for the system.")

cpaeWebAuthGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 16)
)
cpaeWebAuthGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeWebAuthEnabled"),
        ("CISCO-PAE-MIB", "cpaeWebAuthSessionPeriod"),
        ("CISCO-PAE-MIB", "cpaeWebAuthLoginPage"),
        ("CISCO-PAE-MIB", "cpaeWebAuthLoginFailedPage"),
        ("CISCO-PAE-MIB", "cpaeWebAuthQuietPeriod"),
        ("CISCO-PAE-MIB", "cpaeWebAuthMaxRetries"),
        ("CISCO-PAE-MIB", "cpaeWebAuthPortEnabled"),
        ("CISCO-PAE-MIB", "cpaeWebAuthPortInitialize"),
        ("CISCO-PAE-MIB", "cpaeWebAuthAaaSessionPeriod"),
        ("CISCO-PAE-MIB", "cpaeWebAuthHostSessionTimeLeft"),
        ("CISCO-PAE-MIB", "cpaeWebAuthHostState"),
        ("CISCO-PAE-MIB", "cpaeWebAuthHostInitialize"))
)
if mibBuilder.loadTexts:
    cpaeWebAuthGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthGroup.setDescription("A collection of object(s) that provides the Web Proxy Authentication configuration and information for the system.")

cpaeAuthConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 17)
)
cpaeAuthConfigGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeAuthReAuthPeriodSrcAdmin"),
        ("CISCO-PAE-MIB", "cpaeAuthReAuthPeriodSrcOper"),
        ("CISCO-PAE-MIB", "cpaeAuthReAuthPeriodOper"),
        ("CISCO-PAE-MIB", "cpaeAuthTimeToNextReAuth"),
        ("CISCO-PAE-MIB", "cpaeAuthReAuthAction"),
        ("CISCO-PAE-MIB", "cpaeAuthReAuthMax"),
        ("CISCO-PAE-MIB", "cpaeAuthIabEnabled"))
)
if mibBuilder.loadTexts:
    cpaeAuthConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpaeAuthConfigGroup.setDescription("A collection of object(s) that provides additional configuration information about an Authenticator PAE.")

cpaeHostInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 18)
)
cpaeHostInfoGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeHostInfoMacAddress"),
        ("CISCO-PAE-MIB", "cpaeHostInfoPostureToken"))
)
if mibBuilder.loadTexts:
    cpaeHostInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cpaeHostInfoGroup.setDescription("A collection of object(s) that provides information about an host connecting to a PAE port.")

cpaeWebAuthAaaFailGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 19)
)
cpaeWebAuthAaaFailGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeWebAuthPortAaaFailPolicy")
)
if mibBuilder.loadTexts:
    cpaeWebAuthAaaFailGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthAaaFailGroup.setDescription("A collection of object(s) that provides Inaccessible Authentication Bypass configuration and information for Web Proxy Authentication in the system.")

cpaeMacAuthBypassGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 20)
)
cpaeMacAuthBypassGroup2.setObjects(
      *(("CISCO-PAE-MIB", "cpaeMacAuthBypassPortTermAction"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassSessionTimeLeft"))
)
if mibBuilder.loadTexts:
    cpaeMacAuthBypassGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassGroup2.setDescription("A collection of object(s) that provides additional information of MAC Auth-bypass feature in the system.")

cpaePortEapolTestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 21)
)
cpaePortEapolTestGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEapolTestLimits"),
        ("CISCO-PAE-MIB", "cpaePortEapolTestResult"),
        ("CISCO-PAE-MIB", "cpaePortEapolTestStatus"))
)
if mibBuilder.loadTexts:
    cpaePortEapolTestGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortEapolTestGroup.setDescription("A collection of object(s) that provides information about if connecting hosts are EAPOL capable.")

cpaeHostInfoGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 22)
)
cpaeHostInfoGroup2.setObjects(
    ("CISCO-PAE-MIB", "cpaeHostInfoMacAddress")
)
if mibBuilder.loadTexts:
    cpaeHostInfoGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostInfoGroup2.setDescription("A collection of object(s) that provides information about an host connecting to a PAE port.")

cpaeMacAuthBypassGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 23)
)
cpaeMacAuthBypassGroup3.setObjects(
    ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortAuthMethod")
)
if mibBuilder.loadTexts:
    cpaeMacAuthBypassGroup3.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassGroup3.setDescription("A collection of object(s) that provides configuration for authentication method for MAC Auth-bypass feature in the system.")

cpaePortAuthFailVlanGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 24)
)
cpaePortAuthFailVlanGroup2.setObjects(
    ("CISCO-PAE-MIB", "cpaeAuthFailVlanMaxAttempts")
)
if mibBuilder.loadTexts:
    cpaePortAuthFailVlanGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortAuthFailVlanGroup2.setDescription("A collection of object(s) that provides configuration for maximum authentication attempts for Auth-Fail Vlan feature in the system.")

cpaeAuthConfigGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 25)
)
cpaeAuthConfigGroup2.setObjects(
    ("CISCO-PAE-MIB", "cpaeAuthPaeState")
)
if mibBuilder.loadTexts:
    cpaeAuthConfigGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthConfigGroup2.setDescription("A collection of object(s) that provides additional states in the PAE state machine.")

cpaeCriticalRecoveryDelayGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 26)
)
cpaeCriticalRecoveryDelayGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeCriticalRecoveryDelay")
)
if mibBuilder.loadTexts:
    cpaeCriticalRecoveryDelayGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeCriticalRecoveryDelayGroup.setDescription("A collection of object(s) that provides recovery delay configuration for 802.1x Critical Authentication in the system.")

cpaeAuthConfigGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 27)
)
cpaeAuthConfigGroup3.setObjects(
      *(("CISCO-PAE-MIB", "cpaeAuthReAuthPeriodSrcAdmin"),
        ("CISCO-PAE-MIB", "cpaeAuthReAuthPeriodSrcOper"),
        ("CISCO-PAE-MIB", "cpaeAuthReAuthPeriodOper"),
        ("CISCO-PAE-MIB", "cpaeAuthTimeToNextReAuth"),
        ("CISCO-PAE-MIB", "cpaeAuthReAuthAction"))
)
if mibBuilder.loadTexts:
    cpaeAuthConfigGroup3.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthConfigGroup3.setDescription("A collection of object(s) that provides configuration and information related to re-authentication of 802.1x ports in the system.")

cpaeAuthConfigGroup4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 28)
)
cpaeAuthConfigGroup4.setObjects(
    ("CISCO-PAE-MIB", "cpaeAuthReAuthMax")
)
if mibBuilder.loadTexts:
    cpaeAuthConfigGroup4.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthConfigGroup4.setDescription("A collection of object(s) that provides configuration of maximum reauthentication attempts of 802.1x ports in the system.")

cpaeAuthIabConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 29)
)
cpaeAuthIabConfigGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeAuthIabEnabled")
)
if mibBuilder.loadTexts:
    cpaeAuthIabConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthIabConfigGroup.setDescription("A collection of object(s) to enable/disable IAB feature on capable interface for the system.")

cpaeGlobalAuthFailVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 30)
)
cpaeGlobalAuthFailVlanGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeGlobalAuthFailMaxAttempts")
)
if mibBuilder.loadTexts:
    cpaeGlobalAuthFailVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeGlobalAuthFailVlanGroup.setDescription("A collection of object(s) that provides global configuration and information about maximum authentication attempts for Auth-Fail Vlan feature in the system.")

cpaeMacAuthBypassCriticalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 31)
)
cpaeMacAuthBypassCriticalGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeMabCriticalRecoveryDelay")
)
if mibBuilder.loadTexts:
    cpaeMacAuthBypassCriticalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassCriticalGroup.setDescription("A collection of object(s) that provides control over critical configuration for Mac Authentication Bypass.")

cpaeWebAuthCriticalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 32)
)
cpaeWebAuthCriticalGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeWebAuthCriticalRecoveryDelay")
)
if mibBuilder.loadTexts:
    cpaeWebAuthCriticalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthCriticalGroup.setDescription("A collection of object(s) that provides control over critical configuration for Web Proxy Authentication.")

cpaeCriticalEapolConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 33)
)
cpaeCriticalEapolConfigGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeCriticalEapolEnabled")
)
if mibBuilder.loadTexts:
    cpaeCriticalEapolConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeCriticalEapolConfigGroup.setDescription("A collection of object(s) that provides EAPOL configuration for 802.1x Critical Authentication in the system.")

cpaeHostPostureTokenGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 34)
)
cpaeHostPostureTokenGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeHostPostureTokenStr")
)
if mibBuilder.loadTexts:
    cpaeHostPostureTokenGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostPostureTokenGroup.setDescription("A collection of object(s) that provides information about Posture Token of an host connecting to a PAE port.")

cpaeMabAuditInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 35)
)
cpaeMabAuditInfoGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeMacAuthBypassPortSessionId"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortUrlRedirect"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortPostureTok"))
)
if mibBuilder.loadTexts:
    cpaeMabAuditInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMabAuditInfoGroup.setDescription("A collection of object(s) that provides information about MAC Auth-Bypass Audit sessions.")

cpaeMabPortIpDevTrackConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 36)
)
cpaeMabPortIpDevTrackConfGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeMabPortIpDevTrackEnabled")
)
if mibBuilder.loadTexts:
    cpaeMabPortIpDevTrackConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMabPortIpDevTrackConfGroup.setDescription("A collection of object(s) that provides configuration and information about MAC Auth-Bypass IP Device Tracking feature.")

cpaePortIpDevTrackConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 37)
)
cpaePortIpDevTrackConfGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaePortIpDevTrackEnabled")
)
if mibBuilder.loadTexts:
    cpaePortIpDevTrackConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortIpDevTrackConfGroup.setDescription("A collection of object(s) that provides configuration and information about 802.1x IP Device Tracking feature.")

cpaeHostUrlRedirectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 38)
)
cpaeHostUrlRedirectGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeHostUrlRedirection")
)
if mibBuilder.loadTexts:
    cpaeHostUrlRedirectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostUrlRedirectGroup.setDescription("A collection of object(s) that provides information about URL-redirection of 802.1x authenticated hosts.")

cpaeWebAuthIpDevTrackingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 39)
)
cpaeWebAuthIpDevTrackingGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeWebAuthPortIpDevTrackEnabled")
)
if mibBuilder.loadTexts:
    cpaeWebAuthIpDevTrackingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthIpDevTrackingGroup.setDescription("A collection of object(s) that provides configuration and information about Web Proxy Authentication IP Device Tracking feature.")

cpaeWebAuthUnAuthTimeoutGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 40)
)
cpaeWebAuthUnAuthTimeoutGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeWebAuthUnAuthStateTimeout")
)
if mibBuilder.loadTexts:
    cpaeWebAuthUnAuthTimeoutGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeWebAuthUnAuthTimeoutGroup.setDescription("A collection of object(s) that provides configuration and information about Init State Timeout of Web Proxy Authentication.")

cpaeHostInfoGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 41)
)
cpaeHostInfoGroup3.setObjects(
      *(("CISCO-PAE-MIB", "cpaeHostInfoUserName"),
        ("CISCO-PAE-MIB", "cpaeHostInfoAddrType"),
        ("CISCO-PAE-MIB", "cpaeHostInfoAddr"))
)
if mibBuilder.loadTexts:
    cpaeHostInfoGroup3.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostInfoGroup3.setDescription("A collection of object(s) that provides user and the address information for 802.1x authenticated host.")

cpaeGlobalSecViolationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 42)
)
cpaeGlobalSecViolationGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeGlobalSecViolationAction")
)
if mibBuilder.loadTexts:
    cpaeGlobalSecViolationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeGlobalSecViolationGroup.setDescription("A collection of object(s) that provides global configuration and information about security violation action on PAE ports in the system.")

cpaeMacAuthBypassPortEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 43)
)
cpaeMacAuthBypassPortEnableGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortEnabled")
)
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassPortEnableGroup.setDescription("A collection of object(s) to enable/disable Mac Auth-Bypass on capable interfaces for the system.")

cpaeMacAuthBypassGroup4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 44)
)
cpaeMacAuthBypassGroup4.setObjects(
      *(("CISCO-PAE-MIB", "cpaeMacAuthBypassReAuthEnabled"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassReAuthTimeout"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassViolation"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassShutdownTimeout"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassAuthFailTimeout"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortInitialize"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortReAuth"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortMacAddress"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortAuthState"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassAcctEnable"))
)
if mibBuilder.loadTexts:
    cpaeMacAuthBypassGroup4.setStatus("current")
if mibBuilder.loadTexts:
    cpaeMacAuthBypassGroup4.setDescription("A collection of object(s) that provides the MAC Auth-Bypass configuration and information for the system.")

cpaeHostSessionIdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 45)
)
cpaeHostSessionIdGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeHostSessionId")
)
if mibBuilder.loadTexts:
    cpaeHostSessionIdGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostSessionIdGroup.setDescription("A collection of object(s) that provides session identification information for 802.1x hosts in the system.")

cpaeHostAuthInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 46)
)
cpaeHostAuthInfoGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeHostAuthPaeState"),
        ("CISCO-PAE-MIB", "cpaeHostBackendState"))
)
if mibBuilder.loadTexts:
    cpaeHostAuthInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeHostAuthInfoGroup.setDescription("A collection of object(s) that provides state machines and authentication information for 802.1x authenticated hosts in the system.")

cpaePortCapabilitiesConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 47)
)
cpaePortCapabilitiesConfigGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaePortCapabilitiesEnabled")
)
if mibBuilder.loadTexts:
    cpaePortCapabilitiesConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortCapabilitiesConfigGroup.setDescription("A collection of object(s) that provides configuration and information about PAE functionalities of ports in the systems.")

cpaeDot1xSuppToGuestVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 48)
)
cpaeDot1xSuppToGuestVlanGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeDot1xSuppToGuestVlanAllowed")
)
if mibBuilder.loadTexts:
    cpaeDot1xSuppToGuestVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeDot1xSuppToGuestVlanGroup.setDescription("A collection of object(s) that provides configuration that allows moving ports with 802.1x supplicants to Guest Vlan.")

cpaeGuestVlanNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 49)
)
cpaeGuestVlanNotifEnableGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeGuestVlanNotifEnable")
)
if mibBuilder.loadTexts:
    cpaeGuestVlanNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeGuestVlanNotifEnableGroup.setDescription("A collection of object(s) that provides control over Guest Vlan related notification(s).")

cpaeAuthFailVlanNotifEnableGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 51)
)
cpaeAuthFailVlanNotifEnableGrp.setObjects(
    ("CISCO-PAE-MIB", "cpaeAuthFailVlanNotifEnable")
)
if mibBuilder.loadTexts:
    cpaeAuthFailVlanNotifEnableGrp.setStatus("current")
if mibBuilder.loadTexts:
    cpaeAuthFailVlanNotifEnableGrp.setDescription("A collection of object(s) that provides control over Auth-Fail Vlan related notification(s).")

cpaePortAuthFailVlanConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 53)
)
cpaePortAuthFailVlanConfigGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaePortAuthFailVlan")
)
if mibBuilder.loadTexts:
    cpaePortAuthFailVlanConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortAuthFailVlanConfigGroup.setDescription("A collection of object(s) that provides the Auth-Fail (Authentication Fail) Vlan configuration for the system.")

cpaePortAuthFailUserInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 54)
)
cpaePortAuthFailUserInfoGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeAuthFailUserName")
)
if mibBuilder.loadTexts:
    cpaePortAuthFailUserInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaePortAuthFailUserInfoGroup.setDescription("A collection of object(s) that provides the Auth-Fail user information for the system.")

cpaeSuppPortProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 55)
)
cpaeSuppPortProfileGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeSuppPortCredentialProfileName"),
        ("CISCO-PAE-MIB", "cpaeSuppPortEapProfileName"))
)
if mibBuilder.loadTexts:
    cpaeSuppPortProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppPortProfileGroup.setDescription("A collection of object(s) that provides Credential and EAP profiles configuration for a Supplicant PAE.")

cpaeSuppHostInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 56)
)
cpaeSuppHostInfoGroup.setObjects(
      *(("CISCO-PAE-MIB", "cpaeSuppHostAuthMacAddress"),
        ("CISCO-PAE-MIB", "cpaeSuppHostPaeState"),
        ("CISCO-PAE-MIB", "cpaeSuppHostBackendState"),
        ("CISCO-PAE-MIB", "cpaeSuppHostStatus"))
)
if mibBuilder.loadTexts:
    cpaeSuppHostInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpaeSuppHostInfoGroup.setDescription("A collection of object(s) that provides information about supplicants in the system.")


# Notification objects

cpaeNoGuestVlanNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 0, 1)
)
cpaeNoGuestVlanNotif.setObjects(
    ("IEEE8021-PAE-MIB", "dot1xAuthPaeState")
)
if mibBuilder.loadTexts:
    cpaeNoGuestVlanNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpaeNoGuestVlanNotif.setDescription("A cpaeNoGuestVlanNotif is sent if a non-802.1x supplicant is detected on a PAE port for which the value of corresponding instance of dot1xAuthAuthControlledPortControl is 'auto' and the value of corresponding instance of cpaeGuestVlanNumber is zero.")

cpaeNoAuthFailVlanNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 0, 2)
)
cpaeNoAuthFailVlanNotif.setObjects(
    ("IEEE8021-PAE-MIB", "dot1xAuthPaeState")
)
if mibBuilder.loadTexts:
    cpaeNoAuthFailVlanNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpaeNoAuthFailVlanNotif.setDescription("A cpaeNoAuthFailVlanNotif is sent if a 802.1x supplicant fails to authenticate on a PAE port for which the value of corresponding instance of dot1xAuthAuthControlledPortControl is 'auto' and the value of corresponding instance of cpaePortAuthFailVlan is zero.")

cpaeGuestVlanNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 0, 3)
)
cpaeGuestVlanNotif.setObjects(
      *(("CISCO-PAE-MIB", "cpaeGuestVlanNumber"),
        ("IEEE8021-PAE-MIB", "dot1xAuthPaeState"))
)
if mibBuilder.loadTexts:
    cpaeGuestVlanNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpaeGuestVlanNotif.setDescription("A cpaeGuestVlanNotif is sent if value of the instance of cpaeGuestVlanNotifEnable is set to 'true', and a PAE port is being moved to the VLAN specified by value of the corresponding instance of cpaeGuestVlanNumber.")

cpaeAuthFailVlanNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 0, 4)
)
cpaeAuthFailVlanNotif.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortAuthFailVlan"),
        ("IEEE8021-PAE-MIB", "dot1xAuthPaeState"))
)
if mibBuilder.loadTexts:
    cpaeAuthFailVlanNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpaeAuthFailVlanNotif.setDescription("A cpaeAuthFailVlanNotif is sent if value of the instance of cpaeAuthFailVlanNotifEnable is set to 'true', and a PAE port is being moved to the VLAN specified by value of the corresponding instance of cpaePortAuthFailVlan.")


# Notifications groups

cpaeNoGuestVlanNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 13)
)
cpaeNoGuestVlanNotifGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotif")
)
if mibBuilder.loadTexts:
    cpaeNoGuestVlanNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpaeNoGuestVlanNotifGroup.setDescription("A collection of notification(s) providing the information for unconfigured Guest Vlan.")

cpaeNoAuthFailVlanNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 14)
)
cpaeNoAuthFailVlanNotifGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotif")
)
if mibBuilder.loadTexts:
    cpaeNoAuthFailVlanNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpaeNoAuthFailVlanNotifGroup.setDescription("A collection of notifications providing the information for unconfigured Auth-Fail Vlan.")

cpaeGuestVlanNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 50)
)
cpaeGuestVlanNotifGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeGuestVlanNotif")
)
if mibBuilder.loadTexts:
    cpaeGuestVlanNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpaeGuestVlanNotifGroup.setDescription("A collection of notifications providing information for Guest Vlan.")

cpaeAuthFailVlanNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 2, 52)
)
cpaeAuthFailVlanNotifGroup.setObjects(
    ("CISCO-PAE-MIB", "cpaeAuthFailVlanNotif")
)
if mibBuilder.loadTexts:
    cpaeAuthFailVlanNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpaeAuthFailVlanNotifGroup.setDescription("A collection of notifications providing information for Auth-Fail Vlan.")


# Agent capabilities


# Module compliance

cpaeCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 1)
)
cpaeCompliance.setObjects(
    ("CISCO-PAE-MIB", "cpaeMultipleHostGroup")
)
if mibBuilder.loadTexts:
    cpaeCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpaeCompliance.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")

cpaeCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 2)
)
cpaeCompliance2.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEntryGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanGroup"))
)
if mibBuilder.loadTexts:
    cpaeCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpaeCompliance2.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")

cpaeCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 3)
)
cpaeCompliance3.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEntryGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanGroup2"),
        ("CISCO-PAE-MIB", "cpaeShutdownTimeoutGroup"))
)
if mibBuilder.loadTexts:
    cpaeCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpaeCompliance3.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")

cpaeCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 4)
)
cpaeCompliance4.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEntryGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanGroup2"),
        ("CISCO-PAE-MIB", "cpaeShutdownTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeRadiusConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeUserGroupGroup"))
)
if mibBuilder.loadTexts:
    cpaeCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpaeCompliance4.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")

cpaeCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 5)
)
cpaeCompliance5.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEntryGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanGroup3"),
        ("CISCO-PAE-MIB", "cpaeShutdownTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeRadiusConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeUserGroupGroup"),
        ("CISCO-PAE-MIB", "cpaePortOperVlanGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthGroup"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup"))
)
if mibBuilder.loadTexts:
    cpaeCompliance5.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cpaeCompliance5.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")

cpaeCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 6)
)
cpaeCompliance6.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEntryGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanGroup3"),
        ("CISCO-PAE-MIB", "cpaeShutdownTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeRadiusConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeUserGroupGroup"),
        ("CISCO-PAE-MIB", "cpaePortOperVlanGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup2"),
        ("CISCO-PAE-MIB", "cpaeWebAuthGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthAaaFailGroup"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup2"),
        ("CISCO-PAE-MIB", "cpaePortEapolTestGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup2"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup2"),
        ("CISCO-PAE-MIB", "cpaeCriticalRecoveryDelayGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassCriticalGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthCriticalGroup"))
)
if mibBuilder.loadTexts:
    cpaeCompliance6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpaeCompliance6.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")

cpaeCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 7)
)
cpaeCompliance7.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEntryGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanGroup3"),
        ("CISCO-PAE-MIB", "cpaeShutdownTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeRadiusConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeUserGroupGroup"),
        ("CISCO-PAE-MIB", "cpaePortOperVlanGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup2"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup3"),
        ("CISCO-PAE-MIB", "cpaeWebAuthGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthAaaFailGroup"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup2"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup3"),
        ("CISCO-PAE-MIB", "cpaePortEapolTestGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup2"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup2"),
        ("CISCO-PAE-MIB", "cpaeCriticalRecoveryDelayGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassCriticalGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthCriticalGroup"),
        ("CISCO-PAE-MIB", "cpaeHostPostureTokenGroup"))
)
if mibBuilder.loadTexts:
    cpaeCompliance7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpaeCompliance7.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")

cpaeCompliance8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 8)
)
cpaeCompliance8.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEntryGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanGroup3"),
        ("CISCO-PAE-MIB", "cpaeShutdownTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeRadiusConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeUserGroupGroup"),
        ("CISCO-PAE-MIB", "cpaePortOperVlanGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup2"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup3"),
        ("CISCO-PAE-MIB", "cpaeWebAuthGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthAaaFailGroup"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup2"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup3"),
        ("CISCO-PAE-MIB", "cpaePortEapolTestGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup2"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup2"),
        ("CISCO-PAE-MIB", "cpaeCriticalRecoveryDelayGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassCriticalGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthCriticalGroup"),
        ("CISCO-PAE-MIB", "cpaeHostPostureTokenGroup"),
        ("CISCO-PAE-MIB", "cpaeMabAuditInfoGroup"),
        ("CISCO-PAE-MIB", "cpaeMabPortIpDevTrackConfGroup"),
        ("CISCO-PAE-MIB", "cpaePortIpDevTrackConfGroup"),
        ("CISCO-PAE-MIB", "cpaeHostUrlRedirectGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthIpDevTrackingGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthUnAuthTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeGlobalAuthFailVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeGlobalSecViolationGroup"),
        ("CISCO-PAE-MIB", "cpaeCriticalEapolConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortEnableGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup4"),
        ("CISCO-PAE-MIB", "cpaeAuthIabConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup3"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup4"))
)
if mibBuilder.loadTexts:
    cpaeCompliance8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpaeCompliance8.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")

cpaeCompliance9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 9)
)
cpaeCompliance9.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEntryGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanGroup3"),
        ("CISCO-PAE-MIB", "cpaeShutdownTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeRadiusConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeUserGroupGroup"),
        ("CISCO-PAE-MIB", "cpaePortOperVlanGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup2"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup3"),
        ("CISCO-PAE-MIB", "cpaeWebAuthGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthAaaFailGroup"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup2"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup3"),
        ("CISCO-PAE-MIB", "cpaePortEapolTestGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup2"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup2"),
        ("CISCO-PAE-MIB", "cpaeCriticalRecoveryDelayGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassCriticalGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthCriticalGroup"),
        ("CISCO-PAE-MIB", "cpaeHostPostureTokenGroup"),
        ("CISCO-PAE-MIB", "cpaeMabAuditInfoGroup"),
        ("CISCO-PAE-MIB", "cpaeMabPortIpDevTrackConfGroup"),
        ("CISCO-PAE-MIB", "cpaePortIpDevTrackConfGroup"),
        ("CISCO-PAE-MIB", "cpaeHostUrlRedirectGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthIpDevTrackingGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthUnAuthTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeGlobalAuthFailVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeGlobalSecViolationGroup"),
        ("CISCO-PAE-MIB", "cpaeCriticalEapolConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortEnableGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup4"),
        ("CISCO-PAE-MIB", "cpaeAuthIabConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup3"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup4"),
        ("CISCO-PAE-MIB", "cpaeHostSessionIdGroup"),
        ("CISCO-PAE-MIB", "cpaeHostAuthInfoGroup"),
        ("CISCO-PAE-MIB", "cpaePortCapabilitiesConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeDot1xSuppToGuestVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanNotifEnableGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeAuthFailVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeAuthFailVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanConfigGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailUserInfoGroup"))
)
if mibBuilder.loadTexts:
    cpaeCompliance9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpaeCompliance9.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")

cpaeCompliance10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 220, 2, 1, 10)
)
cpaeCompliance10.setObjects(
      *(("CISCO-PAE-MIB", "cpaePortEntryGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanGroup3"),
        ("CISCO-PAE-MIB", "cpaeShutdownTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeRadiusConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeUserGroupGroup"),
        ("CISCO-PAE-MIB", "cpaePortOperVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeNoGuestVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeNoAuthFailVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup2"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup3"),
        ("CISCO-PAE-MIB", "cpaeWebAuthGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthAaaFailGroup"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup2"),
        ("CISCO-PAE-MIB", "cpaeHostInfoGroup3"),
        ("CISCO-PAE-MIB", "cpaePortEapolTestGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanGroup2"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup2"),
        ("CISCO-PAE-MIB", "cpaeCriticalRecoveryDelayGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassCriticalGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthCriticalGroup"),
        ("CISCO-PAE-MIB", "cpaeHostPostureTokenGroup"),
        ("CISCO-PAE-MIB", "cpaeMabAuditInfoGroup"),
        ("CISCO-PAE-MIB", "cpaeMabPortIpDevTrackConfGroup"),
        ("CISCO-PAE-MIB", "cpaePortIpDevTrackConfGroup"),
        ("CISCO-PAE-MIB", "cpaeHostUrlRedirectGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthIpDevTrackingGroup"),
        ("CISCO-PAE-MIB", "cpaeWebAuthUnAuthTimeoutGroup"),
        ("CISCO-PAE-MIB", "cpaeGlobalAuthFailVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeGlobalSecViolationGroup"),
        ("CISCO-PAE-MIB", "cpaeCriticalEapolConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassPortEnableGroup"),
        ("CISCO-PAE-MIB", "cpaeMacAuthBypassGroup4"),
        ("CISCO-PAE-MIB", "cpaeAuthIabConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup3"),
        ("CISCO-PAE-MIB", "cpaeAuthConfigGroup4"),
        ("CISCO-PAE-MIB", "cpaeHostSessionIdGroup"),
        ("CISCO-PAE-MIB", "cpaeHostAuthInfoGroup"),
        ("CISCO-PAE-MIB", "cpaePortCapabilitiesConfigGroup"),
        ("CISCO-PAE-MIB", "cpaeDot1xSuppToGuestVlanGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanNotifEnableGroup"),
        ("CISCO-PAE-MIB", "cpaeGuestVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaeAuthFailVlanNotifEnableGrp"),
        ("CISCO-PAE-MIB", "cpaeAuthFailVlanNotifGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailVlanConfigGroup"),
        ("CISCO-PAE-MIB", "cpaePortAuthFailUserInfoGroup"),
        ("CISCO-PAE-MIB", "cpaeSuppPortProfileGroup"),
        ("CISCO-PAE-MIB", "cpaeSuppHostInfoGroup"))
)
if mibBuilder.loadTexts:
    cpaeCompliance10.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpaeCompliance10.setDescription("The compliance statement for devices that implement the CISCO-PAE-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PAE-MIB",
    **{"ReAuthPeriodSource": ReAuthPeriodSource,
       "CpaeAuthState": CpaeAuthState,
       "ciscoPaeMIB": ciscoPaeMIB,
       "cpaeMIBNotification": cpaeMIBNotification,
       "cpaeNoGuestVlanNotif": cpaeNoGuestVlanNotif,
       "cpaeNoAuthFailVlanNotif": cpaeNoAuthFailVlanNotif,
       "cpaeGuestVlanNotif": cpaeGuestVlanNotif,
       "cpaeAuthFailVlanNotif": cpaeAuthFailVlanNotif,
       "cpaeMIBObject": cpaeMIBObject,
       "cpaePortTable": cpaePortTable,
       "cpaePortEntry": cpaePortEntry,
       "cpaeMultipleHost": cpaeMultipleHost,
       "cpaePortMode": cpaePortMode,
       "cpaeGuestVlanNumber": cpaeGuestVlanNumber,
       "cpaeInGuestVlan": cpaeInGuestVlan,
       "cpaeShutdownTimeoutEnabled": cpaeShutdownTimeoutEnabled,
       "cpaePortAuthFailVlan": cpaePortAuthFailVlan,
       "cpaePortOperVlan": cpaePortOperVlan,
       "cpaePortOperVlanType": cpaePortOperVlanType,
       "cpaeAuthFailVlanMaxAttempts": cpaeAuthFailVlanMaxAttempts,
       "cpaePortCapabilitiesEnabled": cpaePortCapabilitiesEnabled,
       "cpaeGuestVlanId": cpaeGuestVlanId,
       "cpaeShutdownTimeout": cpaeShutdownTimeout,
       "cpaeRadiusAccountingEnabled": cpaeRadiusAccountingEnabled,
       "cpaeUserGroupTable": cpaeUserGroupTable,
       "cpaeUserGroupEntry": cpaeUserGroupEntry,
       "cpaeUserGroupName": cpaeUserGroupName,
       "cpaeUserGroupUserIndex": cpaeUserGroupUserIndex,
       "cpaeUserGroupUserName": cpaeUserGroupUserName,
       "cpaeUserGroupUserAddrType": cpaeUserGroupUserAddrType,
       "cpaeUserGroupUserAddr": cpaeUserGroupUserAddr,
       "cpaeUserGroupUserInterface": cpaeUserGroupUserInterface,
       "cpaeUserGroupUserVlan": cpaeUserGroupUserVlan,
       "cpaeAuthFailUserTable": cpaeAuthFailUserTable,
       "cpaeAuthFailUserEntry": cpaeAuthFailUserEntry,
       "cpaeAuthFailUserName": cpaeAuthFailUserName,
       "cpaeNotificationControl": cpaeNotificationControl,
       "cpaeNoGuestVlanNotifEnable": cpaeNoGuestVlanNotifEnable,
       "cpaeNoAuthFailVlanNotifEnable": cpaeNoAuthFailVlanNotifEnable,
       "cpaeGuestVlanNotifEnable": cpaeGuestVlanNotifEnable,
       "cpaeAuthFailVlanNotifEnable": cpaeAuthFailVlanNotifEnable,
       "cpaeMacAuthBypass": cpaeMacAuthBypass,
       "cpaeMacAuthBypassReAuthTimeout": cpaeMacAuthBypassReAuthTimeout,
       "cpaeMacAuthBypassReAuthEnabled": cpaeMacAuthBypassReAuthEnabled,
       "cpaeMacAuthBypassViolation": cpaeMacAuthBypassViolation,
       "cpaeMacAuthBypassShutdownTimeout": cpaeMacAuthBypassShutdownTimeout,
       "cpaeMacAuthBypassAuthFailTimeout": cpaeMacAuthBypassAuthFailTimeout,
       "cpaeMacAuthBypassPortTable": cpaeMacAuthBypassPortTable,
       "cpaeMacAuthBypassPortEntry": cpaeMacAuthBypassPortEntry,
       "cpaeMacAuthBypassPortEnabled": cpaeMacAuthBypassPortEnabled,
       "cpaeMacAuthBypassPortInitialize": cpaeMacAuthBypassPortInitialize,
       "cpaeMacAuthBypassPortReAuth": cpaeMacAuthBypassPortReAuth,
       "cpaeMacAuthBypassPortMacAddress": cpaeMacAuthBypassPortMacAddress,
       "cpaeMacAuthBypassPortAuthState": cpaeMacAuthBypassPortAuthState,
       "cpaeMacAuthBypassPortTermAction": cpaeMacAuthBypassPortTermAction,
       "cpaeMacAuthBypassSessionTimeLeft": cpaeMacAuthBypassSessionTimeLeft,
       "cpaeMacAuthBypassPortAuthMethod": cpaeMacAuthBypassPortAuthMethod,
       "cpaeMacAuthBypassPortSessionId": cpaeMacAuthBypassPortSessionId,
       "cpaeMacAuthBypassPortUrlRedirect": cpaeMacAuthBypassPortUrlRedirect,
       "cpaeMacAuthBypassPortPostureTok": cpaeMacAuthBypassPortPostureTok,
       "cpaeMacAuthBypassAcctEnable": cpaeMacAuthBypassAcctEnable,
       "cpaeMabCriticalRecoveryDelay": cpaeMabCriticalRecoveryDelay,
       "cpaeMabPortIpDevTrackConfTable": cpaeMabPortIpDevTrackConfTable,
       "cpaeMabPortIpDevTrackConfEntry": cpaeMabPortIpDevTrackConfEntry,
       "cpaeMabPortIpDevTrackEnabled": cpaeMabPortIpDevTrackEnabled,
       "cpaeWebAuth": cpaeWebAuth,
       "cpaeWebAuthEnabled": cpaeWebAuthEnabled,
       "cpaeWebAuthSessionPeriod": cpaeWebAuthSessionPeriod,
       "cpaeWebAuthLoginPage": cpaeWebAuthLoginPage,
       "cpaeWebAuthLoginFailedPage": cpaeWebAuthLoginFailedPage,
       "cpaeWebAuthQuietPeriod": cpaeWebAuthQuietPeriod,
       "cpaeWebAuthMaxRetries": cpaeWebAuthMaxRetries,
       "cpaeWebAuthPortTable": cpaeWebAuthPortTable,
       "cpaeWebAuthPortEntry": cpaeWebAuthPortEntry,
       "cpaeWebAuthPortEnabled": cpaeWebAuthPortEnabled,
       "cpaeWebAuthPortInitialize": cpaeWebAuthPortInitialize,
       "cpaeWebAuthPortAaaFailPolicy": cpaeWebAuthPortAaaFailPolicy,
       "cpaeWebAuthPortIpDevTrackEnabled": cpaeWebAuthPortIpDevTrackEnabled,
       "cpaeWebAuthHostTable": cpaeWebAuthHostTable,
       "cpaeWebAuthHostEntry": cpaeWebAuthHostEntry,
       "cpaeWebAuthHostAddrType": cpaeWebAuthHostAddrType,
       "cpaeWebAuthHostAddress": cpaeWebAuthHostAddress,
       "cpaeWebAuthAaaSessionPeriod": cpaeWebAuthAaaSessionPeriod,
       "cpaeWebAuthHostSessionTimeLeft": cpaeWebAuthHostSessionTimeLeft,
       "cpaeWebAuthHostState": cpaeWebAuthHostState,
       "cpaeWebAuthHostInitialize": cpaeWebAuthHostInitialize,
       "cpaeWebAuthCriticalRecoveryDelay": cpaeWebAuthCriticalRecoveryDelay,
       "cpaeWebAuthUnAuthStateTimeout": cpaeWebAuthUnAuthStateTimeout,
       "cpaeAuthConfigTable": cpaeAuthConfigTable,
       "cpaeAuthConfigEntry": cpaeAuthConfigEntry,
       "cpaeAuthReAuthPeriodSrcAdmin": cpaeAuthReAuthPeriodSrcAdmin,
       "cpaeAuthReAuthPeriodSrcOper": cpaeAuthReAuthPeriodSrcOper,
       "cpaeAuthReAuthPeriodOper": cpaeAuthReAuthPeriodOper,
       "cpaeAuthTimeToNextReAuth": cpaeAuthTimeToNextReAuth,
       "cpaeAuthReAuthAction": cpaeAuthReAuthAction,
       "cpaeAuthReAuthMax": cpaeAuthReAuthMax,
       "cpaeAuthIabEnabled": cpaeAuthIabEnabled,
       "cpaeAuthPaeState": cpaeAuthPaeState,
       "cpaeHostInfoTable": cpaeHostInfoTable,
       "cpaeHostInfoEntry": cpaeHostInfoEntry,
       "cpaeHostInfoHostIndex": cpaeHostInfoHostIndex,
       "cpaeHostInfoMacAddress": cpaeHostInfoMacAddress,
       "cpaeHostInfoPostureToken": cpaeHostInfoPostureToken,
       "cpaeHostInfoUserName": cpaeHostInfoUserName,
       "cpaeHostInfoAddrType": cpaeHostInfoAddrType,
       "cpaeHostInfoAddr": cpaeHostInfoAddr,
       "cpaeHostPostureTokenStr": cpaeHostPostureTokenStr,
       "cpaeHostUrlRedirection": cpaeHostUrlRedirection,
       "cpaeHostAuthPaeState": cpaeHostAuthPaeState,
       "cpaeHostBackendState": cpaeHostBackendState,
       "cpaeHostSessionId": cpaeHostSessionId,
       "cpaePortEapolTestLimits": cpaePortEapolTestLimits,
       "cpaePortEapolTestTable": cpaePortEapolTestTable,
       "cpaePortEapolTestEntry": cpaePortEapolTestEntry,
       "cpaePortEapolTestResult": cpaePortEapolTestResult,
       "cpaePortEapolTestStatus": cpaePortEapolTestStatus,
       "cpaeCriticalConfig": cpaeCriticalConfig,
       "cpaeCriticalEapolEnabled": cpaeCriticalEapolEnabled,
       "cpaeCriticalRecoveryDelay": cpaeCriticalRecoveryDelay,
       "cpaePortIpDevTrackConfigTable": cpaePortIpDevTrackConfigTable,
       "cpaePortIpDevTrackConfigEntry": cpaePortIpDevTrackConfigEntry,
       "cpaePortIpDevTrackEnabled": cpaePortIpDevTrackEnabled,
       "cpaeGlobalAuthFailMaxAttempts": cpaeGlobalAuthFailMaxAttempts,
       "cpaeGlobalSecViolationAction": cpaeGlobalSecViolationAction,
       "cpaeDot1xSuppToGuestVlanAllowed": cpaeDot1xSuppToGuestVlanAllowed,
       "cpaeSupplicantObjects": cpaeSupplicantObjects,
       "cpaeSuppPortTable": cpaeSuppPortTable,
       "cpaeSuppPortEntry": cpaeSuppPortEntry,
       "cpaeSuppPortCredentialProfileName": cpaeSuppPortCredentialProfileName,
       "cpaeSuppPortEapProfileName": cpaeSuppPortEapProfileName,
       "cpaeSuppHostInfoTable": cpaeSuppHostInfoTable,
       "cpaeSuppHostInfoEntry": cpaeSuppHostInfoEntry,
       "cpaeSuppHostInfoSuppIndex": cpaeSuppHostInfoSuppIndex,
       "cpaeSuppHostAuthMacAddress": cpaeSuppHostAuthMacAddress,
       "cpaeSuppHostPaeState": cpaeSuppHostPaeState,
       "cpaeSuppHostBackendState": cpaeSuppHostBackendState,
       "cpaeSuppHostStatus": cpaeSuppHostStatus,
       "cpaeMIBConformance": cpaeMIBConformance,
       "cpaeMIBCompliances": cpaeMIBCompliances,
       "cpaeCompliance": cpaeCompliance,
       "cpaeCompliance2": cpaeCompliance2,
       "cpaeCompliance3": cpaeCompliance3,
       "cpaeCompliance4": cpaeCompliance4,
       "cpaeCompliance5": cpaeCompliance5,
       "cpaeCompliance6": cpaeCompliance6,
       "cpaeCompliance7": cpaeCompliance7,
       "cpaeCompliance8": cpaeCompliance8,
       "cpaeCompliance9": cpaeCompliance9,
       "cpaeCompliance10": cpaeCompliance10,
       "cpaeMIBGroups": cpaeMIBGroups,
       "cpaeMultipleHostGroup": cpaeMultipleHostGroup,
       "cpaePortEntryGroup": cpaePortEntryGroup,
       "cpaeGuestVlanGroup": cpaeGuestVlanGroup,
       "cpaeGuestVlanGroup2": cpaeGuestVlanGroup2,
       "cpaeShutdownTimeoutGroup": cpaeShutdownTimeoutGroup,
       "cpaeRadiusConfigGroup": cpaeRadiusConfigGroup,
       "cpaeUserGroupGroup": cpaeUserGroupGroup,
       "cpaeGuestVlanGroup3": cpaeGuestVlanGroup3,
       "cpaePortOperVlanGroup": cpaePortOperVlanGroup,
       "cpaePortAuthFailVlanGroup": cpaePortAuthFailVlanGroup,
       "cpaeNoGuestVlanNotifEnableGrp": cpaeNoGuestVlanNotifEnableGrp,
       "cpaeNoAuthFailVlanNotifEnableGrp": cpaeNoAuthFailVlanNotifEnableGrp,
       "cpaeNoGuestVlanNotifGroup": cpaeNoGuestVlanNotifGroup,
       "cpaeNoAuthFailVlanNotifGroup": cpaeNoAuthFailVlanNotifGroup,
       "cpaeMacAuthBypassGroup": cpaeMacAuthBypassGroup,
       "cpaeWebAuthGroup": cpaeWebAuthGroup,
       "cpaeAuthConfigGroup": cpaeAuthConfigGroup,
       "cpaeHostInfoGroup": cpaeHostInfoGroup,
       "cpaeWebAuthAaaFailGroup": cpaeWebAuthAaaFailGroup,
       "cpaeMacAuthBypassGroup2": cpaeMacAuthBypassGroup2,
       "cpaePortEapolTestGroup": cpaePortEapolTestGroup,
       "cpaeHostInfoGroup2": cpaeHostInfoGroup2,
       "cpaeMacAuthBypassGroup3": cpaeMacAuthBypassGroup3,
       "cpaePortAuthFailVlanGroup2": cpaePortAuthFailVlanGroup2,
       "cpaeAuthConfigGroup2": cpaeAuthConfigGroup2,
       "cpaeCriticalRecoveryDelayGroup": cpaeCriticalRecoveryDelayGroup,
       "cpaeAuthConfigGroup3": cpaeAuthConfigGroup3,
       "cpaeAuthConfigGroup4": cpaeAuthConfigGroup4,
       "cpaeAuthIabConfigGroup": cpaeAuthIabConfigGroup,
       "cpaeGlobalAuthFailVlanGroup": cpaeGlobalAuthFailVlanGroup,
       "cpaeMacAuthBypassCriticalGroup": cpaeMacAuthBypassCriticalGroup,
       "cpaeWebAuthCriticalGroup": cpaeWebAuthCriticalGroup,
       "cpaeCriticalEapolConfigGroup": cpaeCriticalEapolConfigGroup,
       "cpaeHostPostureTokenGroup": cpaeHostPostureTokenGroup,
       "cpaeMabAuditInfoGroup": cpaeMabAuditInfoGroup,
       "cpaeMabPortIpDevTrackConfGroup": cpaeMabPortIpDevTrackConfGroup,
       "cpaePortIpDevTrackConfGroup": cpaePortIpDevTrackConfGroup,
       "cpaeHostUrlRedirectGroup": cpaeHostUrlRedirectGroup,
       "cpaeWebAuthIpDevTrackingGroup": cpaeWebAuthIpDevTrackingGroup,
       "cpaeWebAuthUnAuthTimeoutGroup": cpaeWebAuthUnAuthTimeoutGroup,
       "cpaeHostInfoGroup3": cpaeHostInfoGroup3,
       "cpaeGlobalSecViolationGroup": cpaeGlobalSecViolationGroup,
       "cpaeMacAuthBypassPortEnableGroup": cpaeMacAuthBypassPortEnableGroup,
       "cpaeMacAuthBypassGroup4": cpaeMacAuthBypassGroup4,
       "cpaeHostSessionIdGroup": cpaeHostSessionIdGroup,
       "cpaeHostAuthInfoGroup": cpaeHostAuthInfoGroup,
       "cpaePortCapabilitiesConfigGroup": cpaePortCapabilitiesConfigGroup,
       "cpaeDot1xSuppToGuestVlanGroup": cpaeDot1xSuppToGuestVlanGroup,
       "cpaeGuestVlanNotifEnableGroup": cpaeGuestVlanNotifEnableGroup,
       "cpaeGuestVlanNotifGroup": cpaeGuestVlanNotifGroup,
       "cpaeAuthFailVlanNotifEnableGrp": cpaeAuthFailVlanNotifEnableGrp,
       "cpaeAuthFailVlanNotifGroup": cpaeAuthFailVlanNotifGroup,
       "cpaePortAuthFailVlanConfigGroup": cpaePortAuthFailVlanConfigGroup,
       "cpaePortAuthFailUserInfoGroup": cpaePortAuthFailUserInfoGroup,
       "cpaeSuppPortProfileGroup": cpaeSuppPortProfileGroup,
       "cpaeSuppHostInfoGroup": cpaeSuppHostInfoGroup}
)
