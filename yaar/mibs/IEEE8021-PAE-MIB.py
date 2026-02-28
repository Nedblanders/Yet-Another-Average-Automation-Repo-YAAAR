# SNMP MIB module (IEEE8021-PAE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IEEE8021-PAE-MIB.my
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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

ieee8021paeMIB = ModuleIdentity(
    (1, 0, 8802, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ieee8021paeMIB.setRevisions(
        ("2004-06-22 00:00",
         "2001-01-16 00:00")
    )
if mibBuilder.loadTexts:
    ieee8021paeMIB.setLastUpdated("200406220000Z")
if mibBuilder.loadTexts:
    ieee8021paeMIB.setOrganization("IEEE 802.1 Working Group")
if mibBuilder.loadTexts:
    ieee8021paeMIB.setContactInfo("http://grouper.ieee.org/groups/802/1/index.html")
if mibBuilder.loadTexts:
    ieee8021paeMIB.setDescription("The Port Access Entity module for managing IEEE 802.1X.")


# Types definitions


# TEXTUAL-CONVENTIONS



class PaeControlledDirections(TextualConvention, Integer32):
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
        description = "The control mode values for the Authenticator PAE."


class PaeControlledPortStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("authorized", 1),
          ("unauthorized", 2))
    )

    if mibBuilder.loadTexts:
        description = "The status values of the Authenticator PAE controlled Port."


class PaeControlledPortControl(TextualConvention, Integer32):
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
        description = "The control values of the Authenticator PAE controlled Port."


# MIB Managed Objects in the order of their OIDs

_PaeMIBObjects_ObjectIdentity = ObjectIdentity
paeMIBObjects = _PaeMIBObjects_ObjectIdentity(
    (1, 0, 8802, 1, 1, 1, 1)
)
_Dot1xPaeSystem_ObjectIdentity = ObjectIdentity
dot1xPaeSystem = _Dot1xPaeSystem_ObjectIdentity(
    (1, 0, 8802, 1, 1, 1, 1, 1)
)


class _Dot1xPaeSystemAuthControl_Type(Integer32):
    """Custom type dot1xPaeSystemAuthControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_Dot1xPaeSystemAuthControl_Type.__name__ = "Integer32"
_Dot1xPaeSystemAuthControl_Object = MibScalar
dot1xPaeSystemAuthControl = _Dot1xPaeSystemAuthControl_Object(
    (1, 0, 8802, 1, 1, 1, 1, 1, 1),
    _Dot1xPaeSystemAuthControl_Type()
)
dot1xPaeSystemAuthControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xPaeSystemAuthControl.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaeSystemAuthControl.setReference("802.1X-2001 9.6.1, SystemAuthControl, 802.1X-2004 9.6.1, SystemAuthControl")
if mibBuilder.loadTexts:
    dot1xPaeSystemAuthControl.setDescription("The administrative enable/disable state for Port Access Control in a System.")
_Dot1xPaePortTable_Object = MibTable
dot1xPaePortTable = _Dot1xPaePortTable_Object(
    (1, 0, 8802, 1, 1, 1, 1, 1, 2)
)
if mibBuilder.loadTexts:
    dot1xPaePortTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaePortTable.setReference("802.1X-2001 9.6.1, 802.1X-2004 9.6.1")
if mibBuilder.loadTexts:
    dot1xPaePortTable.setDescription("A table of system level information for each port supported by the Port Access Entity. An entry appears in this table for each port of this system.")
_Dot1xPaePortEntry_Object = MibTableRow
dot1xPaePortEntry = _Dot1xPaePortEntry_Object(
    (1, 0, 8802, 1, 1, 1, 1, 1, 2, 1)
)
dot1xPaePortEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    dot1xPaePortEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaePortEntry.setDescription("The Port number, protocol version, and initialization control for a Port.")
_Dot1xPaePortNumber_Type = InterfaceIndex
_Dot1xPaePortNumber_Object = MibTableColumn
dot1xPaePortNumber = _Dot1xPaePortNumber_Object(
    (1, 0, 8802, 1, 1, 1, 1, 1, 2, 1, 1),
    _Dot1xPaePortNumber_Type()
)
dot1xPaePortNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dot1xPaePortNumber.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaePortNumber.setReference("802.1X-2001 9.6.1, Port number, 802.1X-2004 9.6.1, Port number")
if mibBuilder.loadTexts:
    dot1xPaePortNumber.setDescription("The Port number associated with this Port.")
_Dot1xPaePortProtocolVersion_Type = Unsigned32
_Dot1xPaePortProtocolVersion_Object = MibTableColumn
dot1xPaePortProtocolVersion = _Dot1xPaePortProtocolVersion_Object(
    (1, 0, 8802, 1, 1, 1, 1, 1, 2, 1, 2),
    _Dot1xPaePortProtocolVersion_Type()
)
dot1xPaePortProtocolVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xPaePortProtocolVersion.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaePortProtocolVersion.setReference("802.1X-2001 9.6.1, Protocol version, 802.1X-2004 9.6.1, Protocol version")
if mibBuilder.loadTexts:
    dot1xPaePortProtocolVersion.setDescription("The protocol version associated with this Port.")


class _Dot1xPaePortCapabilities_Type(Bits):
    """Custom type dot1xPaePortCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("dot1xPaePortAuthCapable", 0),
          ("dot1xPaePortSuppCapable", 1))
    )

_Dot1xPaePortCapabilities_Type.__name__ = "Bits"
_Dot1xPaePortCapabilities_Object = MibTableColumn
dot1xPaePortCapabilities = _Dot1xPaePortCapabilities_Object(
    (1, 0, 8802, 1, 1, 1, 1, 1, 2, 1, 3),
    _Dot1xPaePortCapabilities_Type()
)
dot1xPaePortCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xPaePortCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaePortCapabilities.setReference("802.1X-2001 9.6.1, PAE Capabilities, 802.1X-2004 9.6.1, PAE Capabilities")
if mibBuilder.loadTexts:
    dot1xPaePortCapabilities.setDescription("Indicates the PAE functionality that this Port supports and that may be managed through this MIB.")
_Dot1xPaePortInitialize_Type = TruthValue
_Dot1xPaePortInitialize_Object = MibTableColumn
dot1xPaePortInitialize = _Dot1xPaePortInitialize_Object(
    (1, 0, 8802, 1, 1, 1, 1, 1, 2, 1, 4),
    _Dot1xPaePortInitialize_Type()
)
dot1xPaePortInitialize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xPaePortInitialize.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaePortInitialize.setReference("802.1X-2001 9.6.1.3, Initialize Port, 802.1X-2004 9.6.1.3, Initialize Port")
if mibBuilder.loadTexts:
    dot1xPaePortInitialize.setDescription("The initialization control for this Port. Setting this attribute TRUE causes the Port to be initialized. The attribute value reverts to FALSE once initialization has completed.")
_Dot1xPaePortReauthenticate_Type = TruthValue
_Dot1xPaePortReauthenticate_Object = MibTableColumn
dot1xPaePortReauthenticate = _Dot1xPaePortReauthenticate_Object(
    (1, 0, 8802, 1, 1, 1, 1, 1, 2, 1, 5),
    _Dot1xPaePortReauthenticate_Type()
)
dot1xPaePortReauthenticate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xPaePortReauthenticate.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaePortReauthenticate.setReference("802.1X-2001 9.4.1.3 Reauthenticate, 802.1X-2004 9.4.1.3 Reauthenticate")
if mibBuilder.loadTexts:
    dot1xPaePortReauthenticate.setDescription("The reauthentication control for this port. Setting this attribute TRUE causes the Authenticator PAE state machine for the Port to reauthenticate the Supplicant. Setting this attribute FALSE has no effect. This attribute always returns FALSE when it is read.")
_Dot1xPaeAuthenticator_ObjectIdentity = ObjectIdentity
dot1xPaeAuthenticator = _Dot1xPaeAuthenticator_ObjectIdentity(
    (1, 0, 8802, 1, 1, 1, 1, 2)
)
_Dot1xAuthConfigTable_Object = MibTable
dot1xAuthConfigTable = _Dot1xAuthConfigTable_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    dot1xAuthConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthConfigTable.setReference("802.1X-2001 9.4.1 Authenticator Configuration, 802.1X-2004 9.4.1 Authenticator Configuration")
if mibBuilder.loadTexts:
    dot1xAuthConfigTable.setDescription("A table that contains the configuration objects for the Authenticator PAE associated with each port. An entry appears in this table for each port that may authenticate access to itself.")
_Dot1xAuthConfigEntry_Object = MibTableRow
dot1xAuthConfigEntry = _Dot1xAuthConfigEntry_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1)
)
dot1xAuthConfigEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    dot1xAuthConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthConfigEntry.setDescription("The configuration information for an Authenticator PAE.")


class _Dot1xAuthPaeState_Type(Integer32):
    """Custom type dot1xAuthPaeState based on Integer32"""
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
        *(("initialize", 1),
          ("disconnected", 2),
          ("connecting", 3),
          ("authenticating", 4),
          ("authenticated", 5),
          ("aborting", 6),
          ("held", 7),
          ("forceAuth", 8),
          ("forceUnauth", 9),
          ("restart", 10))
    )


_Dot1xAuthPaeState_Type.__name__ = "Integer32"
_Dot1xAuthPaeState_Object = MibTableColumn
dot1xAuthPaeState = _Dot1xAuthPaeState_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 1),
    _Dot1xAuthPaeState_Type()
)
dot1xAuthPaeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthPaeState.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthPaeState.setReference("802.1X-2001 9.4.1, Authenticator PAE state, 802.1X-2004 9.4.1, Authenticator PAE state")
if mibBuilder.loadTexts:
    dot1xAuthPaeState.setDescription("The current value of the Authenticator PAE state machine.")


class _Dot1xAuthBackendAuthState_Type(Integer32):
    """Custom type dot1xAuthBackendAuthState based on Integer32"""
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


_Dot1xAuthBackendAuthState_Type.__name__ = "Integer32"
_Dot1xAuthBackendAuthState_Object = MibTableColumn
dot1xAuthBackendAuthState = _Dot1xAuthBackendAuthState_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 2),
    _Dot1xAuthBackendAuthState_Type()
)
dot1xAuthBackendAuthState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthBackendAuthState.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthBackendAuthState.setReference("802.1X-2001 9.4.1, Backend Authentication state, 802.1X-2004 9.4.1, Backend Authentication state")
if mibBuilder.loadTexts:
    dot1xAuthBackendAuthState.setDescription("The current state of the Backend Authentication state machine.")
_Dot1xAuthAdminControlledDirections_Type = PaeControlledDirections
_Dot1xAuthAdminControlledDirections_Object = MibTableColumn
dot1xAuthAdminControlledDirections = _Dot1xAuthAdminControlledDirections_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 3),
    _Dot1xAuthAdminControlledDirections_Type()
)
dot1xAuthAdminControlledDirections.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthAdminControlledDirections.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthAdminControlledDirections.setReference("802.1X-2001 9.4.1, Admin Control Mode, 802.1X-2004 9.4.1, Admin Control Mode")
if mibBuilder.loadTexts:
    dot1xAuthAdminControlledDirections.setDescription("The current value of the administrative controlled directions parameter for the Port.")
_Dot1xAuthOperControlledDirections_Type = PaeControlledDirections
_Dot1xAuthOperControlledDirections_Object = MibTableColumn
dot1xAuthOperControlledDirections = _Dot1xAuthOperControlledDirections_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 4),
    _Dot1xAuthOperControlledDirections_Type()
)
dot1xAuthOperControlledDirections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthOperControlledDirections.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthOperControlledDirections.setReference("802.1X-2001 9.4.1, Oper Control Mode, 802.1X-2004 9.4.1, Oper Control Mode")
if mibBuilder.loadTexts:
    dot1xAuthOperControlledDirections.setDescription("The current value of the operational controlled directions parameter for the Port.")
_Dot1xAuthAuthControlledPortStatus_Type = PaeControlledPortStatus
_Dot1xAuthAuthControlledPortStatus_Object = MibTableColumn
dot1xAuthAuthControlledPortStatus = _Dot1xAuthAuthControlledPortStatus_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 5),
    _Dot1xAuthAuthControlledPortStatus_Type()
)
dot1xAuthAuthControlledPortStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthControlledPortStatus.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthAuthControlledPortStatus.setReference("802.1X-2001 9.4.1, AuthControlledPortStatus, 802.1X-2004 9.4.1, AuthControlledPortStatus")
if mibBuilder.loadTexts:
    dot1xAuthAuthControlledPortStatus.setDescription("The current value of the controlled Port status parameter for the Port.")
_Dot1xAuthAuthControlledPortControl_Type = PaeControlledPortControl
_Dot1xAuthAuthControlledPortControl_Object = MibTableColumn
dot1xAuthAuthControlledPortControl = _Dot1xAuthAuthControlledPortControl_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 6),
    _Dot1xAuthAuthControlledPortControl_Type()
)
dot1xAuthAuthControlledPortControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthAuthControlledPortControl.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthAuthControlledPortControl.setReference("802.1X-2001 9.4.1, AuthControlledPortControl, 802.1X-2004 9.4.1, AuthControlledPortControl")
if mibBuilder.loadTexts:
    dot1xAuthAuthControlledPortControl.setDescription("The current value of the controlled Port control parameter for the Port.")


class _Dot1xAuthQuietPeriod_Type(Unsigned32):
    """Custom type dot1xAuthQuietPeriod based on Unsigned32"""
    defaultValue = 60


_Dot1xAuthQuietPeriod_Type.__name__ = "Unsigned32"
_Dot1xAuthQuietPeriod_Object = MibTableColumn
dot1xAuthQuietPeriod = _Dot1xAuthQuietPeriod_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 7),
    _Dot1xAuthQuietPeriod_Type()
)
dot1xAuthQuietPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthQuietPeriod.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthQuietPeriod.setReference("802.1X-2001 9.4.1, quietPeriod, 802.1X-2004 9.4.1, quietPeriod")
if mibBuilder.loadTexts:
    dot1xAuthQuietPeriod.setDescription("The value, in seconds, of the quietPeriod constant currently in use by the Authenticator PAE state machine.")


class _Dot1xAuthTxPeriod_Type(Unsigned32):
    """Custom type dot1xAuthTxPeriod based on Unsigned32"""
    defaultValue = 30


_Dot1xAuthTxPeriod_Type.__name__ = "Unsigned32"
_Dot1xAuthTxPeriod_Object = MibTableColumn
dot1xAuthTxPeriod = _Dot1xAuthTxPeriod_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 8),
    _Dot1xAuthTxPeriod_Type()
)
dot1xAuthTxPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthTxPeriod.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthTxPeriod.setReference("802.1X-2001 9.4.1, txPeriod")
if mibBuilder.loadTexts:
    dot1xAuthTxPeriod.setDescription("The value, in seconds, of the txPeriod constant currently in use by the Authenticator PAE state machine.")


class _Dot1xAuthSuppTimeout_Type(Unsigned32):
    """Custom type dot1xAuthSuppTimeout based on Unsigned32"""
    defaultValue = 30


_Dot1xAuthSuppTimeout_Type.__name__ = "Unsigned32"
_Dot1xAuthSuppTimeout_Object = MibTableColumn
dot1xAuthSuppTimeout = _Dot1xAuthSuppTimeout_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 9),
    _Dot1xAuthSuppTimeout_Type()
)
dot1xAuthSuppTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthSuppTimeout.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthSuppTimeout.setReference("802.1X-2001 9.4.1, suppTimeout, 802.1X-2004 9.4.1, suppTimeout")
if mibBuilder.loadTexts:
    dot1xAuthSuppTimeout.setDescription("The value, in seconds, of the suppTimeout constant currently in use by the Backend Authentication state machine.")


class _Dot1xAuthServerTimeout_Type(Unsigned32):
    """Custom type dot1xAuthServerTimeout based on Unsigned32"""
    defaultValue = 30


_Dot1xAuthServerTimeout_Type.__name__ = "Unsigned32"
_Dot1xAuthServerTimeout_Object = MibTableColumn
dot1xAuthServerTimeout = _Dot1xAuthServerTimeout_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 10),
    _Dot1xAuthServerTimeout_Type()
)
dot1xAuthServerTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthServerTimeout.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthServerTimeout.setReference("802.1X-2001 9.4.1, serverTimeout, 802.1X-2004 9.4.1, serverTimeout")
if mibBuilder.loadTexts:
    dot1xAuthServerTimeout.setDescription("The value, in seconds, of the serverTimeout constant currently in use by the Backend Authentication state machine.")


class _Dot1xAuthMaxReq_Type(Unsigned32):
    """Custom type dot1xAuthMaxReq based on Unsigned32"""
    defaultValue = 2


_Dot1xAuthMaxReq_Type.__name__ = "Unsigned32"
_Dot1xAuthMaxReq_Object = MibTableColumn
dot1xAuthMaxReq = _Dot1xAuthMaxReq_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 11),
    _Dot1xAuthMaxReq_Type()
)
dot1xAuthMaxReq.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthMaxReq.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthMaxReq.setReference("802.1X-2001 9.4.1, maxReq")
if mibBuilder.loadTexts:
    dot1xAuthMaxReq.setDescription("The value of the maxReq constant currently in use by the Backend Authentication state machine.")


class _Dot1xAuthReAuthPeriod_Type(Unsigned32):
    """Custom type dot1xAuthReAuthPeriod based on Unsigned32"""
    defaultValue = 3600


_Dot1xAuthReAuthPeriod_Type.__name__ = "Unsigned32"
_Dot1xAuthReAuthPeriod_Object = MibTableColumn
dot1xAuthReAuthPeriod = _Dot1xAuthReAuthPeriod_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 12),
    _Dot1xAuthReAuthPeriod_Type()
)
dot1xAuthReAuthPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthReAuthPeriod.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthReAuthPeriod.setReference("802.1X-2001 9.4.1, reAuthPeriod, 802.1X-2004 9.4.1, reAuthPeriod")
if mibBuilder.loadTexts:
    dot1xAuthReAuthPeriod.setDescription("The value, in seconds, of the reAuthPeriod constant currently in use by the Reauthentication Timer state machine.")


class _Dot1xAuthReAuthEnabled_Type(TruthValue):
    """Custom type dot1xAuthReAuthEnabled based on TruthValue"""
    defaultValue = 2


_Dot1xAuthReAuthEnabled_Type.__name__ = "TruthValue"
_Dot1xAuthReAuthEnabled_Object = MibTableColumn
dot1xAuthReAuthEnabled = _Dot1xAuthReAuthEnabled_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 13),
    _Dot1xAuthReAuthEnabled_Type()
)
dot1xAuthReAuthEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthReAuthEnabled.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthReAuthEnabled.setReference("802.1X-2001 9.4.1, reAuthEnabled, 802.1X-2004 9.4.1, reAuthEnabled")
if mibBuilder.loadTexts:
    dot1xAuthReAuthEnabled.setDescription("The enable/disable control used by the Reauthentication Timer state machine (8.5.5.1).")
_Dot1xAuthKeyTxEnabled_Type = TruthValue
_Dot1xAuthKeyTxEnabled_Object = MibTableColumn
dot1xAuthKeyTxEnabled = _Dot1xAuthKeyTxEnabled_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 1, 1, 14),
    _Dot1xAuthKeyTxEnabled_Type()
)
dot1xAuthKeyTxEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xAuthKeyTxEnabled.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthKeyTxEnabled.setReference("802.1X-2001 9.4.1, keyTransmissionEnabled, 802.1X-2004 9.4.1, keyTransmissionEnabled")
if mibBuilder.loadTexts:
    dot1xAuthKeyTxEnabled.setDescription("The value of the keyTransmissionEnabled constant currently in use by the Authenticator PAE state machine.")
_Dot1xAuthStatsTable_Object = MibTable
dot1xAuthStatsTable = _Dot1xAuthStatsTable_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2)
)
if mibBuilder.loadTexts:
    dot1xAuthStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthStatsTable.setReference("802.1X-2001 9.4.2 Authenticator Statistics, 802.1X-2004 9.4.2 Authenticator Statistics")
if mibBuilder.loadTexts:
    dot1xAuthStatsTable.setDescription("A table that contains the statistics objects for the Authenticator PAE associated with each Port. An entry appears in this table for each port that may authenticate access to itself.")
_Dot1xAuthStatsEntry_Object = MibTableRow
dot1xAuthStatsEntry = _Dot1xAuthStatsEntry_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1)
)
dot1xAuthStatsEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    dot1xAuthStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthStatsEntry.setDescription("The statistics information for an Authenticator PAE.")
_Dot1xAuthEapolFramesRx_Type = Counter32
_Dot1xAuthEapolFramesRx_Object = MibTableColumn
dot1xAuthEapolFramesRx = _Dot1xAuthEapolFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 1),
    _Dot1xAuthEapolFramesRx_Type()
)
dot1xAuthEapolFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapolFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthEapolFramesRx.setReference("802.1X-2001 9.4.2, EAPOL frames received, 802.1X-2004 9.4.2, EAPOL frames received")
if mibBuilder.loadTexts:
    dot1xAuthEapolFramesRx.setDescription("The number of valid EAPOL frames of any type that have been received by this Authenticator.")
_Dot1xAuthEapolFramesTx_Type = Counter32
_Dot1xAuthEapolFramesTx_Object = MibTableColumn
dot1xAuthEapolFramesTx = _Dot1xAuthEapolFramesTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 2),
    _Dot1xAuthEapolFramesTx_Type()
)
dot1xAuthEapolFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapolFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthEapolFramesTx.setReference("802.1X-2001 9.4.2, EAPOL frames transmitted, 802.1X-2004 9.4.2, EAPOL frames transmitted")
if mibBuilder.loadTexts:
    dot1xAuthEapolFramesTx.setDescription("The number of EAPOL frames of any type that have been transmitted by this Authenticator.")
_Dot1xAuthEapolStartFramesRx_Type = Counter32
_Dot1xAuthEapolStartFramesRx_Object = MibTableColumn
dot1xAuthEapolStartFramesRx = _Dot1xAuthEapolStartFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 3),
    _Dot1xAuthEapolStartFramesRx_Type()
)
dot1xAuthEapolStartFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapolStartFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthEapolStartFramesRx.setReference("802.1X-2001 9.4.2, EAPOL Start frames received, 802.1X-2004 9.4.2, EAPOL Start frames received")
if mibBuilder.loadTexts:
    dot1xAuthEapolStartFramesRx.setDescription("The number of EAPOL Start frames that have been received by this Authenticator.")
_Dot1xAuthEapolLogoffFramesRx_Type = Counter32
_Dot1xAuthEapolLogoffFramesRx_Object = MibTableColumn
dot1xAuthEapolLogoffFramesRx = _Dot1xAuthEapolLogoffFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 4),
    _Dot1xAuthEapolLogoffFramesRx_Type()
)
dot1xAuthEapolLogoffFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapolLogoffFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthEapolLogoffFramesRx.setReference("802.1X-2001 9.4.2, EAPOL Logoff frames received, 802.1X-2004 9.4.2, EAPOL Logoff frames received")
if mibBuilder.loadTexts:
    dot1xAuthEapolLogoffFramesRx.setDescription("The number of EAPOL Logoff frames that have been received by this Authenticator.")
_Dot1xAuthEapolRespIdFramesRx_Type = Counter32
_Dot1xAuthEapolRespIdFramesRx_Object = MibTableColumn
dot1xAuthEapolRespIdFramesRx = _Dot1xAuthEapolRespIdFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 5),
    _Dot1xAuthEapolRespIdFramesRx_Type()
)
dot1xAuthEapolRespIdFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapolRespIdFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthEapolRespIdFramesRx.setReference("802.1X-2001 9.4.2, EAPOL Resp/Id frames received, 802.1X-2004 9.4.2, EAPOL Resp/Id frames received")
if mibBuilder.loadTexts:
    dot1xAuthEapolRespIdFramesRx.setDescription("The number of EAP Resp/Id frames that have been received by this Authenticator.")
_Dot1xAuthEapolRespFramesRx_Type = Counter32
_Dot1xAuthEapolRespFramesRx_Object = MibTableColumn
dot1xAuthEapolRespFramesRx = _Dot1xAuthEapolRespFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 6),
    _Dot1xAuthEapolRespFramesRx_Type()
)
dot1xAuthEapolRespFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapolRespFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthEapolRespFramesRx.setReference("802.1X-2001 9.4.2, EAPOL Response frames received, 802.1X-2004 9.4.2, EAPOL Response frames received")
if mibBuilder.loadTexts:
    dot1xAuthEapolRespFramesRx.setDescription("The number of valid EAP Response frames (other than Resp/Id frames) that have been received by this Authenticator.")
_Dot1xAuthEapolReqIdFramesTx_Type = Counter32
_Dot1xAuthEapolReqIdFramesTx_Object = MibTableColumn
dot1xAuthEapolReqIdFramesTx = _Dot1xAuthEapolReqIdFramesTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 7),
    _Dot1xAuthEapolReqIdFramesTx_Type()
)
dot1xAuthEapolReqIdFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapolReqIdFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthEapolReqIdFramesTx.setReference("802.1X-2001 9.4.2, EAPOL Req/Id frames transmitted, 802.1X-2004 9.4.2, EAPOL Req/Id frames transmitted")
if mibBuilder.loadTexts:
    dot1xAuthEapolReqIdFramesTx.setDescription("The number of EAP Req/Id frames that have been transmitted by this Authenticator.")
_Dot1xAuthEapolReqFramesTx_Type = Counter32
_Dot1xAuthEapolReqFramesTx_Object = MibTableColumn
dot1xAuthEapolReqFramesTx = _Dot1xAuthEapolReqFramesTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 8),
    _Dot1xAuthEapolReqFramesTx_Type()
)
dot1xAuthEapolReqFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapolReqFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthEapolReqFramesTx.setReference("802.1X-2001 9.4.2, EAPOL Request frames transmitted, 802.1X-2004 9.4.2, EAPOL Request frames transmitted")
if mibBuilder.loadTexts:
    dot1xAuthEapolReqFramesTx.setDescription("The number of EAP Request frames (other than Rq/Id frames) that have been transmitted by this Authenticator.")
_Dot1xAuthInvalidEapolFramesRx_Type = Counter32
_Dot1xAuthInvalidEapolFramesRx_Object = MibTableColumn
dot1xAuthInvalidEapolFramesRx = _Dot1xAuthInvalidEapolFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 9),
    _Dot1xAuthInvalidEapolFramesRx_Type()
)
dot1xAuthInvalidEapolFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthInvalidEapolFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthInvalidEapolFramesRx.setReference("802.1X-2001 9.4.2, Invalid EAPOL frames received, 802.1X-2004 9.4.2, Invalid EAPOL frames received")
if mibBuilder.loadTexts:
    dot1xAuthInvalidEapolFramesRx.setDescription("The number of EAPOL frames that have been received by this Authenticator in which the frame type is not recognized.")
_Dot1xAuthEapLengthErrorFramesRx_Type = Counter32
_Dot1xAuthEapLengthErrorFramesRx_Object = MibTableColumn
dot1xAuthEapLengthErrorFramesRx = _Dot1xAuthEapLengthErrorFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 10),
    _Dot1xAuthEapLengthErrorFramesRx_Type()
)
dot1xAuthEapLengthErrorFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapLengthErrorFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthEapLengthErrorFramesRx.setReference("802.1X-2001 9.4.2, EAP length error frames received, 802.1X-2004 9.4.2, EAP length error frames received")
if mibBuilder.loadTexts:
    dot1xAuthEapLengthErrorFramesRx.setDescription("The number of EAPOL frames that have been received by this Authenticator in which the Packet Body Length field is invalid.")
_Dot1xAuthLastEapolFrameVersion_Type = Unsigned32
_Dot1xAuthLastEapolFrameVersion_Object = MibTableColumn
dot1xAuthLastEapolFrameVersion = _Dot1xAuthLastEapolFrameVersion_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 11),
    _Dot1xAuthLastEapolFrameVersion_Type()
)
dot1xAuthLastEapolFrameVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthLastEapolFrameVersion.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthLastEapolFrameVersion.setReference("802.1X-2001 9.4.2, Last EAPOL frame version, 802.1X-2004 9.4.2, Last EAPOL frame version")
if mibBuilder.loadTexts:
    dot1xAuthLastEapolFrameVersion.setDescription("The protocol version number carried in the most recently received EAPOL frame.")
_Dot1xAuthLastEapolFrameSource_Type = MacAddress
_Dot1xAuthLastEapolFrameSource_Object = MibTableColumn
dot1xAuthLastEapolFrameSource = _Dot1xAuthLastEapolFrameSource_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 2, 1, 12),
    _Dot1xAuthLastEapolFrameSource_Type()
)
dot1xAuthLastEapolFrameSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthLastEapolFrameSource.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthLastEapolFrameSource.setReference("802.1X-2001 9.4.2, Last EAPOL frame source, 802.1X-2004 9.4.2, Last EAPOL frame source")
if mibBuilder.loadTexts:
    dot1xAuthLastEapolFrameSource.setDescription("The source MAC address carried in the most recently received EAPOL frame.")
_Dot1xAuthDiagTable_Object = MibTable
dot1xAuthDiagTable = _Dot1xAuthDiagTable_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3)
)
if mibBuilder.loadTexts:
    dot1xAuthDiagTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthDiagTable.setReference("802.1X-2001 9.4.3 Authenticator Diagnostics")
if mibBuilder.loadTexts:
    dot1xAuthDiagTable.setDescription("A table that contains the diagnostics objects for the Authenticator PAE associated with each Port. An entry appears in this table for each port that may authenticate access to itself.")
_Dot1xAuthDiagEntry_Object = MibTableRow
dot1xAuthDiagEntry = _Dot1xAuthDiagEntry_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1)
)
dot1xAuthDiagEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    dot1xAuthDiagEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthDiagEntry.setDescription("The diagnostics information for an Authenticator PAE.")
_Dot1xAuthEntersConnecting_Type = Counter32
_Dot1xAuthEntersConnecting_Object = MibTableColumn
dot1xAuthEntersConnecting = _Dot1xAuthEntersConnecting_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 1),
    _Dot1xAuthEntersConnecting_Type()
)
dot1xAuthEntersConnecting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEntersConnecting.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthEntersConnecting.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.1")
if mibBuilder.loadTexts:
    dot1xAuthEntersConnecting.setDescription("Counts the number of times that the state machine transitions to the CONNECTING state from any other state.")
_Dot1xAuthEapLogoffsWhileConnecting_Type = Counter32
_Dot1xAuthEapLogoffsWhileConnecting_Object = MibTableColumn
dot1xAuthEapLogoffsWhileConnecting = _Dot1xAuthEapLogoffsWhileConnecting_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 2),
    _Dot1xAuthEapLogoffsWhileConnecting_Type()
)
dot1xAuthEapLogoffsWhileConnecting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEapLogoffsWhileConnecting.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthEapLogoffsWhileConnecting.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.2")
if mibBuilder.loadTexts:
    dot1xAuthEapLogoffsWhileConnecting.setDescription("Counts the number of times that the state machine transitions from CONNECTING to DISCONNECTED as a result of receiving an EAPOL-Logoff message.")
_Dot1xAuthEntersAuthenticating_Type = Counter32
_Dot1xAuthEntersAuthenticating_Object = MibTableColumn
dot1xAuthEntersAuthenticating = _Dot1xAuthEntersAuthenticating_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 3),
    _Dot1xAuthEntersAuthenticating_Type()
)
dot1xAuthEntersAuthenticating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthEntersAuthenticating.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthEntersAuthenticating.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.3")
if mibBuilder.loadTexts:
    dot1xAuthEntersAuthenticating.setDescription("Counts the number of times that the state machine transitions from CONNECTING to AUTHENTICATING, as a result of an EAP-Response/Identity message being received from the Supplicant.")
_Dot1xAuthAuthSuccessWhileAuthenticating_Type = Counter32
_Dot1xAuthAuthSuccessWhileAuthenticating_Object = MibTableColumn
dot1xAuthAuthSuccessWhileAuthenticating = _Dot1xAuthAuthSuccessWhileAuthenticating_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 4),
    _Dot1xAuthAuthSuccessWhileAuthenticating_Type()
)
dot1xAuthAuthSuccessWhileAuthenticating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthSuccessWhileAuthenticating.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthAuthSuccessWhileAuthenticating.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.4")
if mibBuilder.loadTexts:
    dot1xAuthAuthSuccessWhileAuthenticating.setDescription("Counts the number of times that the state machine transitions from AUTHENTICATING to AUTHENTICATED, as a result of the Backend Authentication state machine indicating successful authentication of the Supplicant (authSuccess = TRUE).")
_Dot1xAuthAuthTimeoutsWhileAuthenticating_Type = Counter32
_Dot1xAuthAuthTimeoutsWhileAuthenticating_Object = MibTableColumn
dot1xAuthAuthTimeoutsWhileAuthenticating = _Dot1xAuthAuthTimeoutsWhileAuthenticating_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 5),
    _Dot1xAuthAuthTimeoutsWhileAuthenticating_Type()
)
dot1xAuthAuthTimeoutsWhileAuthenticating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthTimeoutsWhileAuthenticating.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthAuthTimeoutsWhileAuthenticating.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.5")
if mibBuilder.loadTexts:
    dot1xAuthAuthTimeoutsWhileAuthenticating.setDescription("Counts the number of times that the state machine transitions from AUTHENTICATING to ABORTING, as a result of the Backend Authentication state machine indicating authentication timeout (authTimeout = TRUE).")
_Dot1xAuthAuthFailWhileAuthenticating_Type = Counter32
_Dot1xAuthAuthFailWhileAuthenticating_Object = MibTableColumn
dot1xAuthAuthFailWhileAuthenticating = _Dot1xAuthAuthFailWhileAuthenticating_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 6),
    _Dot1xAuthAuthFailWhileAuthenticating_Type()
)
dot1xAuthAuthFailWhileAuthenticating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthFailWhileAuthenticating.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthAuthFailWhileAuthenticating.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.6")
if mibBuilder.loadTexts:
    dot1xAuthAuthFailWhileAuthenticating.setDescription("Counts the number of times that the state machine transitions from AUTHENTICATING to HELD, as a result of the Backend Authentication state machine indicating authentication failure (authFail = TRUE).")
_Dot1xAuthAuthReauthsWhileAuthenticating_Type = Counter32
_Dot1xAuthAuthReauthsWhileAuthenticating_Object = MibTableColumn
dot1xAuthAuthReauthsWhileAuthenticating = _Dot1xAuthAuthReauthsWhileAuthenticating_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 7),
    _Dot1xAuthAuthReauthsWhileAuthenticating_Type()
)
dot1xAuthAuthReauthsWhileAuthenticating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthReauthsWhileAuthenticating.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthAuthReauthsWhileAuthenticating.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.7")
if mibBuilder.loadTexts:
    dot1xAuthAuthReauthsWhileAuthenticating.setDescription("Counts the number of times that the state machine transitions from AUTHENTICATING to ABORTING, as a result of a reauthentication request (reAuthenticate = TRUE).")
_Dot1xAuthAuthEapStartsWhileAuthenticating_Type = Counter32
_Dot1xAuthAuthEapStartsWhileAuthenticating_Object = MibTableColumn
dot1xAuthAuthEapStartsWhileAuthenticating = _Dot1xAuthAuthEapStartsWhileAuthenticating_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 8),
    _Dot1xAuthAuthEapStartsWhileAuthenticating_Type()
)
dot1xAuthAuthEapStartsWhileAuthenticating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapStartsWhileAuthenticating.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapStartsWhileAuthenticating.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.8")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapStartsWhileAuthenticating.setDescription("Counts the number of times that the state machine transitions from AUTHENTICATING to ABORTING, as a result of an EAPOL-Start message being received from the Supplicant.")
_Dot1xAuthAuthEapLogoffWhileAuthenticating_Type = Counter32
_Dot1xAuthAuthEapLogoffWhileAuthenticating_Object = MibTableColumn
dot1xAuthAuthEapLogoffWhileAuthenticating = _Dot1xAuthAuthEapLogoffWhileAuthenticating_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 9),
    _Dot1xAuthAuthEapLogoffWhileAuthenticating_Type()
)
dot1xAuthAuthEapLogoffWhileAuthenticating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapLogoffWhileAuthenticating.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapLogoffWhileAuthenticating.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.9")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapLogoffWhileAuthenticating.setDescription("Counts the number of times that the state machine transitions from AUTHENTICATING to ABORTING, as a result of an EAPOL-Logoff message being received from the Supplicant.")
_Dot1xAuthAuthReauthsWhileAuthenticated_Type = Counter32
_Dot1xAuthAuthReauthsWhileAuthenticated_Object = MibTableColumn
dot1xAuthAuthReauthsWhileAuthenticated = _Dot1xAuthAuthReauthsWhileAuthenticated_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 10),
    _Dot1xAuthAuthReauthsWhileAuthenticated_Type()
)
dot1xAuthAuthReauthsWhileAuthenticated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthReauthsWhileAuthenticated.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthAuthReauthsWhileAuthenticated.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.10")
if mibBuilder.loadTexts:
    dot1xAuthAuthReauthsWhileAuthenticated.setDescription("Counts the number of times that the state machine transitions from AUTHENTICATED to CONNECTING, as a result of a reauthentication request (reAuthenticate = TRUE).")
_Dot1xAuthAuthEapStartsWhileAuthenticated_Type = Counter32
_Dot1xAuthAuthEapStartsWhileAuthenticated_Object = MibTableColumn
dot1xAuthAuthEapStartsWhileAuthenticated = _Dot1xAuthAuthEapStartsWhileAuthenticated_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 11),
    _Dot1xAuthAuthEapStartsWhileAuthenticated_Type()
)
dot1xAuthAuthEapStartsWhileAuthenticated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapStartsWhileAuthenticated.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapStartsWhileAuthenticated.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.11")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapStartsWhileAuthenticated.setDescription("Counts the number of times that the state machine transitions from AUTHENTICATED to CONNECTING, as a result of an EAPOL-Start message being received from the Supplicant.")
_Dot1xAuthAuthEapLogoffWhileAuthenticated_Type = Counter32
_Dot1xAuthAuthEapLogoffWhileAuthenticated_Object = MibTableColumn
dot1xAuthAuthEapLogoffWhileAuthenticated = _Dot1xAuthAuthEapLogoffWhileAuthenticated_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 12),
    _Dot1xAuthAuthEapLogoffWhileAuthenticated_Type()
)
dot1xAuthAuthEapLogoffWhileAuthenticated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapLogoffWhileAuthenticated.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapLogoffWhileAuthenticated.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.4.2.12")
if mibBuilder.loadTexts:
    dot1xAuthAuthEapLogoffWhileAuthenticated.setDescription("Counts the number of times that the state machine transitions from AUTHENTICATED to DISCONNECTED, as a result of an EAPOL-Logoff message being received from the Supplicant.")
_Dot1xAuthBackendResponses_Type = Counter32
_Dot1xAuthBackendResponses_Object = MibTableColumn
dot1xAuthBackendResponses = _Dot1xAuthBackendResponses_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 13),
    _Dot1xAuthBackendResponses_Type()
)
dot1xAuthBackendResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthBackendResponses.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthBackendResponses.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.6.2.1")
if mibBuilder.loadTexts:
    dot1xAuthBackendResponses.setDescription("Counts the number of times that the state machine sends an initial Access-Request packet to the Authentication server (i.e., executes sendRespToServer on entry to the RESPONSE state). Indicates that the Authenticator attempted communication with the Authentication Server.")
_Dot1xAuthBackendAccessChallenges_Type = Counter32
_Dot1xAuthBackendAccessChallenges_Object = MibTableColumn
dot1xAuthBackendAccessChallenges = _Dot1xAuthBackendAccessChallenges_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 14),
    _Dot1xAuthBackendAccessChallenges_Type()
)
dot1xAuthBackendAccessChallenges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthBackendAccessChallenges.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthBackendAccessChallenges.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.6.2.2")
if mibBuilder.loadTexts:
    dot1xAuthBackendAccessChallenges.setDescription("Counts the number of times that the state machine receives an initial Access-Challenge packet from the Authentication server (i.e., aReq becomes TRUE, causing exit from the RESPONSE state). Indicates that the Authentication Server has communication with the Authenticator.")
_Dot1xAuthBackendOtherRequestsToSupplicant_Type = Counter32
_Dot1xAuthBackendOtherRequestsToSupplicant_Object = MibTableColumn
dot1xAuthBackendOtherRequestsToSupplicant = _Dot1xAuthBackendOtherRequestsToSupplicant_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 15),
    _Dot1xAuthBackendOtherRequestsToSupplicant_Type()
)
dot1xAuthBackendOtherRequestsToSupplicant.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthBackendOtherRequestsToSupplicant.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthBackendOtherRequestsToSupplicant.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.6.2.3")
if mibBuilder.loadTexts:
    dot1xAuthBackendOtherRequestsToSupplicant.setDescription("Counts the number of times that the state machine sends an EAP-Request packet (other than an Identity, Notification, Failure or Success message) to the Supplicant (i.e., executes txReq on entry to the REQUEST state). Indicates that the Authenticator chose an EAP-method.")
_Dot1xAuthBackendNonNakResponsesFromSupplicant_Type = Counter32
_Dot1xAuthBackendNonNakResponsesFromSupplicant_Object = MibTableColumn
dot1xAuthBackendNonNakResponsesFromSupplicant = _Dot1xAuthBackendNonNakResponsesFromSupplicant_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 16),
    _Dot1xAuthBackendNonNakResponsesFromSupplicant_Type()
)
dot1xAuthBackendNonNakResponsesFromSupplicant.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthBackendNonNakResponsesFromSupplicant.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthBackendNonNakResponsesFromSupplicant.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.6.2.4")
if mibBuilder.loadTexts:
    dot1xAuthBackendNonNakResponsesFromSupplicant.setDescription("Counts the number of times that the state machine receives a response from the Supplicant to an initial EAP-Request, and the response is something other than EAP-NAK (i.e., rxResp becomes TRUE, causing the state machine to transition from REQUEST to RESPONSE, and the response is not an EAP-NAK). Indicates that the Supplicant can respond to the Authenticators chosen EAP-method.")
_Dot1xAuthBackendAuthSuccesses_Type = Counter32
_Dot1xAuthBackendAuthSuccesses_Object = MibTableColumn
dot1xAuthBackendAuthSuccesses = _Dot1xAuthBackendAuthSuccesses_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 17),
    _Dot1xAuthBackendAuthSuccesses_Type()
)
dot1xAuthBackendAuthSuccesses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthBackendAuthSuccesses.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthBackendAuthSuccesses.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.6.2.5")
if mibBuilder.loadTexts:
    dot1xAuthBackendAuthSuccesses.setDescription("Counts the number of times that the state machine receives an EAP-Success message from the Authentication Server (i.e., aSuccess becomes TRUE, causing a transition from RESPONSE to SUCCESS). Indicates that the Supplicant has successfully authenticated to the Authentication Server.")
_Dot1xAuthBackendAuthFails_Type = Counter32
_Dot1xAuthBackendAuthFails_Object = MibTableColumn
dot1xAuthBackendAuthFails = _Dot1xAuthBackendAuthFails_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 3, 1, 18),
    _Dot1xAuthBackendAuthFails_Type()
)
dot1xAuthBackendAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthBackendAuthFails.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xAuthBackendAuthFails.setReference("802.1X-2001 9.4.2, 802.1X-2001 8.5.6.2.6")
if mibBuilder.loadTexts:
    dot1xAuthBackendAuthFails.setDescription("Counts the number of times that the state machine receives an EAP-Failure message from the Authentication Server (i.e., aFail becomes TRUE, causing a transition from RESPONSE to FAIL). Indicates that the Supplicant has not authenticated to the Authentication Server.")
_Dot1xAuthSessionStatsTable_Object = MibTable
dot1xAuthSessionStatsTable = _Dot1xAuthSessionStatsTable_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4)
)
if mibBuilder.loadTexts:
    dot1xAuthSessionStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionStatsTable.setReference("802.1X-2001 9.4.4, 802.1X-2004 9.4.4")
if mibBuilder.loadTexts:
    dot1xAuthSessionStatsTable.setDescription("A table that contains the session statistics objects for the Authenticator PAE associated with each Port. An entry appears in this table for each port that may authenticate access to itself.")
_Dot1xAuthSessionStatsEntry_Object = MibTableRow
dot1xAuthSessionStatsEntry = _Dot1xAuthSessionStatsEntry_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1)
)
dot1xAuthSessionStatsEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    dot1xAuthSessionStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionStatsEntry.setDescription("The session statistics information for an Authenticator PAE. This shows the current values being collected for each session that is still in progress, or the final values for the last valid session on each port where there is no session currently active.")
_Dot1xAuthSessionOctetsRx_Type = Counter64
_Dot1xAuthSessionOctetsRx_Object = MibTableColumn
dot1xAuthSessionOctetsRx = _Dot1xAuthSessionOctetsRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1, 1),
    _Dot1xAuthSessionOctetsRx_Type()
)
dot1xAuthSessionOctetsRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthSessionOctetsRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionOctetsRx.setReference("802.1X-2001 9.4.4, Session Octets Received, 802.1X-2004 9.4.4, Session Octets Received")
if mibBuilder.loadTexts:
    dot1xAuthSessionOctetsRx.setDescription("The number of octets received in user data frames on this Port during the session.")
_Dot1xAuthSessionOctetsTx_Type = Counter64
_Dot1xAuthSessionOctetsTx_Object = MibTableColumn
dot1xAuthSessionOctetsTx = _Dot1xAuthSessionOctetsTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1, 2),
    _Dot1xAuthSessionOctetsTx_Type()
)
dot1xAuthSessionOctetsTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthSessionOctetsTx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionOctetsTx.setReference("802.1X-2001 9.4.4, Session Octets Transmitted, 802.1X-2004 9.4.4, Session Octets Transmitted")
if mibBuilder.loadTexts:
    dot1xAuthSessionOctetsTx.setDescription("The number of octets transmitted in user data frames on this Port during the session.")
_Dot1xAuthSessionFramesRx_Type = Counter32
_Dot1xAuthSessionFramesRx_Object = MibTableColumn
dot1xAuthSessionFramesRx = _Dot1xAuthSessionFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1, 3),
    _Dot1xAuthSessionFramesRx_Type()
)
dot1xAuthSessionFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthSessionFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionFramesRx.setReference("802.1X-2001 9.4.4, Session Frames Received, 802.1X-2004 9.4.4, Session Frames Received")
if mibBuilder.loadTexts:
    dot1xAuthSessionFramesRx.setDescription("The number of user data frames received on this Port during the session.")
_Dot1xAuthSessionFramesTx_Type = Counter32
_Dot1xAuthSessionFramesTx_Object = MibTableColumn
dot1xAuthSessionFramesTx = _Dot1xAuthSessionFramesTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1, 4),
    _Dot1xAuthSessionFramesTx_Type()
)
dot1xAuthSessionFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthSessionFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionFramesTx.setReference("802.1X-2001 9.4.4, Session Frames Transmitted, 802.1X-2004 9.4.4, Session Frames Transmitted")
if mibBuilder.loadTexts:
    dot1xAuthSessionFramesTx.setDescription("The number of user data frames transmitted on this Port during the session.")
_Dot1xAuthSessionId_Type = SnmpAdminString
_Dot1xAuthSessionId_Object = MibTableColumn
dot1xAuthSessionId = _Dot1xAuthSessionId_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1, 5),
    _Dot1xAuthSessionId_Type()
)
dot1xAuthSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthSessionId.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionId.setReference("802.1X-2001 9.4.4, Session Identifier, 802.1X-2004 9.4.4, Session Identifier")
if mibBuilder.loadTexts:
    dot1xAuthSessionId.setDescription("A unique identifier for the session, in the form of a printable ASCII string of at least three characters.")


class _Dot1xAuthSessionAuthenticMethod_Type(Integer32):
    """Custom type dot1xAuthSessionAuthenticMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("remoteAuthServer", 1),
          ("localAuthServer", 2))
    )


_Dot1xAuthSessionAuthenticMethod_Type.__name__ = "Integer32"
_Dot1xAuthSessionAuthenticMethod_Object = MibTableColumn
dot1xAuthSessionAuthenticMethod = _Dot1xAuthSessionAuthenticMethod_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1, 6),
    _Dot1xAuthSessionAuthenticMethod_Type()
)
dot1xAuthSessionAuthenticMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthSessionAuthenticMethod.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionAuthenticMethod.setReference("802.1X-2001 9.4.4, Session Authentication Method, 802.1X-2004 9.4.4, Session Authentication Method")
if mibBuilder.loadTexts:
    dot1xAuthSessionAuthenticMethod.setDescription("The authentication method used to establish the session.")
_Dot1xAuthSessionTime_Type = TimeTicks
_Dot1xAuthSessionTime_Object = MibTableColumn
dot1xAuthSessionTime = _Dot1xAuthSessionTime_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1, 7),
    _Dot1xAuthSessionTime_Type()
)
dot1xAuthSessionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthSessionTime.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionTime.setReference("802.1X-2001 9.4.4, Session Time, 802.1X-2004 9.4.4, Session Time")
if mibBuilder.loadTexts:
    dot1xAuthSessionTime.setDescription("The duration of the session in seconds.")


class _Dot1xAuthSessionTerminateCause_Type(Integer32):
    """Custom type dot1xAuthSessionTerminateCause based on Integer32"""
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
              999)
        )
    )
    namedValues = NamedValues(
        *(("supplicantLogoff", 1),
          ("portFailure", 2),
          ("supplicantRestart", 3),
          ("reauthFailed", 4),
          ("authControlForceUnauth", 5),
          ("portReInit", 6),
          ("portAdminDisabled", 7),
          ("notTerminatedYet", 999))
    )


_Dot1xAuthSessionTerminateCause_Type.__name__ = "Integer32"
_Dot1xAuthSessionTerminateCause_Object = MibTableColumn
dot1xAuthSessionTerminateCause = _Dot1xAuthSessionTerminateCause_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1, 8),
    _Dot1xAuthSessionTerminateCause_Type()
)
dot1xAuthSessionTerminateCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthSessionTerminateCause.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionTerminateCause.setReference("802.1X-2001 9.4.4, Session Terminate Cause, 802.1X-2004 9.4.4, Session Terminate Cause")
if mibBuilder.loadTexts:
    dot1xAuthSessionTerminateCause.setDescription("The reason for the session termination.")
_Dot1xAuthSessionUserName_Type = SnmpAdminString
_Dot1xAuthSessionUserName_Object = MibTableColumn
dot1xAuthSessionUserName = _Dot1xAuthSessionUserName_Object(
    (1, 0, 8802, 1, 1, 1, 1, 2, 4, 1, 9),
    _Dot1xAuthSessionUserName_Type()
)
dot1xAuthSessionUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xAuthSessionUserName.setStatus("current")
if mibBuilder.loadTexts:
    dot1xAuthSessionUserName.setReference("802.1X-2001 9.4.4, Session User Name, 802.1X-2004 9.4.4, Session User Name")
if mibBuilder.loadTexts:
    dot1xAuthSessionUserName.setDescription("The User-Name representing the identity of the Supplicant PAE.")
_Dot1xPaeSupplicant_ObjectIdentity = ObjectIdentity
dot1xPaeSupplicant = _Dot1xPaeSupplicant_ObjectIdentity(
    (1, 0, 8802, 1, 1, 1, 1, 3)
)
_Dot1xSuppConfigTable_Object = MibTable
dot1xSuppConfigTable = _Dot1xSuppConfigTable_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    dot1xSuppConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppConfigTable.setReference("802.1X-2001 9.5.1, 802.1X-2004 9.5.1")
if mibBuilder.loadTexts:
    dot1xSuppConfigTable.setDescription("A table that contains the configuration objects for the Supplicant PAE associated with each port. An entry appears in this table for each port that may authenticate itself when challenged by a remote system.")
_Dot1xSuppConfigEntry_Object = MibTableRow
dot1xSuppConfigEntry = _Dot1xSuppConfigEntry_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1, 1)
)
dot1xSuppConfigEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    dot1xSuppConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppConfigEntry.setDescription("The configuration information for a Supplicant PAE.")


class _Dot1xSuppPaeState_Type(Integer32):
    """Custom type dot1xSuppPaeState based on Integer32"""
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


_Dot1xSuppPaeState_Type.__name__ = "Integer32"
_Dot1xSuppPaeState_Object = MibTableColumn
dot1xSuppPaeState = _Dot1xSuppPaeState_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1, 1, 1),
    _Dot1xSuppPaeState_Type()
)
dot1xSuppPaeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppPaeState.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppPaeState.setReference("802.1X-2001 9.5.1, Supplicant PAE State, 802.1X-2004 9.5.1, Supplicant PAE State")
if mibBuilder.loadTexts:
    dot1xSuppPaeState.setDescription("The current state of the Supplicant PAE state machine (8.5.8).")


class _Dot1xSuppHeldPeriod_Type(Unsigned32):
    """Custom type dot1xSuppHeldPeriod based on Unsigned32"""
    defaultValue = 60


_Dot1xSuppHeldPeriod_Type.__name__ = "Unsigned32"
_Dot1xSuppHeldPeriod_Object = MibTableColumn
dot1xSuppHeldPeriod = _Dot1xSuppHeldPeriod_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1, 1, 2),
    _Dot1xSuppHeldPeriod_Type()
)
dot1xSuppHeldPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xSuppHeldPeriod.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppHeldPeriod.setReference("802.1X-2001 9.5.1, heldPeriod, 802.1X-2004 9.5.1, heldPeriod")
if mibBuilder.loadTexts:
    dot1xSuppHeldPeriod.setDescription("The value, in seconds, of the heldPeriod constant currently in use by the Supplicant PAE state machine (8.5.8.1.2).")


class _Dot1xSuppAuthPeriod_Type(Unsigned32):
    """Custom type dot1xSuppAuthPeriod based on Unsigned32"""
    defaultValue = 30


_Dot1xSuppAuthPeriod_Type.__name__ = "Unsigned32"
_Dot1xSuppAuthPeriod_Object = MibTableColumn
dot1xSuppAuthPeriod = _Dot1xSuppAuthPeriod_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1, 1, 3),
    _Dot1xSuppAuthPeriod_Type()
)
dot1xSuppAuthPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xSuppAuthPeriod.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppAuthPeriod.setReference("802.1X-2001 9.5.1, authPeriod, 802.1X-2004 9.5.1, authPeriod")
if mibBuilder.loadTexts:
    dot1xSuppAuthPeriod.setDescription("The value, in seconds, of the authPeriod constant currently in use by the Supplicant PAE state machine (8.5.8.1.2).")


class _Dot1xSuppStartPeriod_Type(Unsigned32):
    """Custom type dot1xSuppStartPeriod based on Unsigned32"""
    defaultValue = 30


_Dot1xSuppStartPeriod_Type.__name__ = "Unsigned32"
_Dot1xSuppStartPeriod_Object = MibTableColumn
dot1xSuppStartPeriod = _Dot1xSuppStartPeriod_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1, 1, 4),
    _Dot1xSuppStartPeriod_Type()
)
dot1xSuppStartPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xSuppStartPeriod.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppStartPeriod.setReference("802.1X-2001 9.5.1, startPeriod, 802.1X-2004 9.5.1, startPeriod")
if mibBuilder.loadTexts:
    dot1xSuppStartPeriod.setDescription("The value, in seconds, of the startPeriod constant currently in use by the Supplicant PAE state machine (8.5.8.1.2).")


class _Dot1xSuppMaxStart_Type(Unsigned32):
    """Custom type dot1xSuppMaxStart based on Unsigned32"""
    defaultValue = 3


_Dot1xSuppMaxStart_Type.__name__ = "Unsigned32"
_Dot1xSuppMaxStart_Object = MibTableColumn
dot1xSuppMaxStart = _Dot1xSuppMaxStart_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1, 1, 5),
    _Dot1xSuppMaxStart_Type()
)
dot1xSuppMaxStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xSuppMaxStart.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppMaxStart.setReference("802.1X-2001 9.5.1, maxStart, 802.1X-2004 9.5.1, maxStart")
if mibBuilder.loadTexts:
    dot1xSuppMaxStart.setDescription("The value of the maxStart constant currently in use by the Supplicant PAE state machine (8.5.8.1.2).")
_Dot1xSuppControlledPortStatus_Type = PaeControlledPortStatus
_Dot1xSuppControlledPortStatus_Object = MibTableColumn
dot1xSuppControlledPortStatus = _Dot1xSuppControlledPortStatus_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1, 1, 6),
    _Dot1xSuppControlledPortStatus_Type()
)
dot1xSuppControlledPortStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppControlledPortStatus.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppControlledPortStatus.setReference("802.1X-2001 9.5.1, Supplicant PAE State, 802.1X-2004 9.5.1, Supplicant PAE State")
if mibBuilder.loadTexts:
    dot1xSuppControlledPortStatus.setDescription("The current state of the Supplicant PAE state machine (8.5.8).")


class _Dot1xSuppAccessCtrlWithAuth_Type(Integer32):
    """Custom type dot1xSuppAccessCtrlWithAuth based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("active", 2))
    )


_Dot1xSuppAccessCtrlWithAuth_Type.__name__ = "Integer32"
_Dot1xSuppAccessCtrlWithAuth_Object = MibTableColumn
dot1xSuppAccessCtrlWithAuth = _Dot1xSuppAccessCtrlWithAuth_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1, 1, 7),
    _Dot1xSuppAccessCtrlWithAuth_Type()
)
dot1xSuppAccessCtrlWithAuth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1xSuppAccessCtrlWithAuth.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppAccessCtrlWithAuth.setReference("802.1X-2004 9.5.1, Supplicant Access Control With Authenticator")
if mibBuilder.loadTexts:
    dot1xSuppAccessCtrlWithAuth.setDescription("The setting for the application of the Supplicant authorization state when the port is operating as both a Supplicant and an Authenticator. inactive indicates the port will not apply the the Supplicant authorization state, using only the Authenticator authorization state to restrict access to the port. active indicates the port will apply the the Supplicant authorization state, as well as the Authenticator authorization state.")


class _Dot1xSuppBackendState_Type(Integer32):
    """Custom type dot1xSuppBackendState based on Integer32"""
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


_Dot1xSuppBackendState_Type.__name__ = "Integer32"
_Dot1xSuppBackendState_Object = MibTableColumn
dot1xSuppBackendState = _Dot1xSuppBackendState_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 1, 1, 8),
    _Dot1xSuppBackendState_Type()
)
dot1xSuppBackendState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppBackendState.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppBackendState.setReference("802.1X-2004 9.5.1, Backend Supplicant state")
if mibBuilder.loadTexts:
    dot1xSuppBackendState.setDescription("The current state of the Supplicant Backend state machine.")
_Dot1xSuppStatsTable_Object = MibTable
dot1xSuppStatsTable = _Dot1xSuppStatsTable_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2)
)
if mibBuilder.loadTexts:
    dot1xSuppStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppStatsTable.setReference("802.1X-2001 9.5.2, 802.1X-2004 9.5.2")
if mibBuilder.loadTexts:
    dot1xSuppStatsTable.setDescription("A table that contains the statistics objects for the Supplicant PAE associated with each port. An entry appears in this table for each port that may authenticate itself when challenged by a remote system.")
_Dot1xSuppStatsEntry_Object = MibTableRow
dot1xSuppStatsEntry = _Dot1xSuppStatsEntry_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1)
)
dot1xSuppStatsEntry.setIndexNames(
    (0, "IEEE8021-PAE-MIB", "dot1xPaePortNumber"),
)
if mibBuilder.loadTexts:
    dot1xSuppStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppStatsEntry.setDescription("The statistics information for a Supplicant PAE.")
_Dot1xSuppEapolFramesRx_Type = Counter32
_Dot1xSuppEapolFramesRx_Object = MibTableColumn
dot1xSuppEapolFramesRx = _Dot1xSuppEapolFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 1),
    _Dot1xSuppEapolFramesRx_Type()
)
dot1xSuppEapolFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppEapolFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppEapolFramesRx.setReference("802.1X-2001 9.5.2, EAPOL frames received, 802.1X-2004 9.5.2, EAPOL frames received")
if mibBuilder.loadTexts:
    dot1xSuppEapolFramesRx.setDescription("The number of EAPOL frames of any type that have been received by this Supplicant.")
_Dot1xSuppEapolFramesTx_Type = Counter32
_Dot1xSuppEapolFramesTx_Object = MibTableColumn
dot1xSuppEapolFramesTx = _Dot1xSuppEapolFramesTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 2),
    _Dot1xSuppEapolFramesTx_Type()
)
dot1xSuppEapolFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppEapolFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppEapolFramesTx.setReference("802.1X-2001 9.5.2, EAPOL frames transmitted, 802.1X-2004 9.5.2, EAPOL frames transmitted")
if mibBuilder.loadTexts:
    dot1xSuppEapolFramesTx.setDescription("The number of EAPOL frames of any type that have been transmitted by this Supplicant.")
_Dot1xSuppEapolStartFramesTx_Type = Counter32
_Dot1xSuppEapolStartFramesTx_Object = MibTableColumn
dot1xSuppEapolStartFramesTx = _Dot1xSuppEapolStartFramesTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 3),
    _Dot1xSuppEapolStartFramesTx_Type()
)
dot1xSuppEapolStartFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppEapolStartFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppEapolStartFramesTx.setReference("802.1X-2001 9.5.2, EAPOL Start frames transmitted, 802.1X-2004 9.5.2, EAPOL Start frames transmitted")
if mibBuilder.loadTexts:
    dot1xSuppEapolStartFramesTx.setDescription("The number of EAPOL Start frames that have been transmitted by this Supplicant.")
_Dot1xSuppEapolLogoffFramesTx_Type = Counter32
_Dot1xSuppEapolLogoffFramesTx_Object = MibTableColumn
dot1xSuppEapolLogoffFramesTx = _Dot1xSuppEapolLogoffFramesTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 4),
    _Dot1xSuppEapolLogoffFramesTx_Type()
)
dot1xSuppEapolLogoffFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppEapolLogoffFramesTx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppEapolLogoffFramesTx.setReference("802.1X-2001 9.5.2, EAPOL Logoff frames transmitted, 802.1X-2004 9.5.2, EAPOL Logoff frames transmitted")
if mibBuilder.loadTexts:
    dot1xSuppEapolLogoffFramesTx.setDescription("The number of EAPOL Logoff frames that have been transmitted by this Supplicant.")
_Dot1xSuppEapolRespIdFramesTx_Type = Counter32
_Dot1xSuppEapolRespIdFramesTx_Object = MibTableColumn
dot1xSuppEapolRespIdFramesTx = _Dot1xSuppEapolRespIdFramesTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 5),
    _Dot1xSuppEapolRespIdFramesTx_Type()
)
dot1xSuppEapolRespIdFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppEapolRespIdFramesTx.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xSuppEapolRespIdFramesTx.setReference("802.1X-2001 9.5.2, EAP Resp/Id frames transmitted, 802.1X-2004 9.5.2, EAP Resp/Id frames transmitted")
if mibBuilder.loadTexts:
    dot1xSuppEapolRespIdFramesTx.setDescription("The number of EAP Resp/Id frames that have been transmitted by this Supplicant.")
_Dot1xSuppEapolRespFramesTx_Type = Counter32
_Dot1xSuppEapolRespFramesTx_Object = MibTableColumn
dot1xSuppEapolRespFramesTx = _Dot1xSuppEapolRespFramesTx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 6),
    _Dot1xSuppEapolRespFramesTx_Type()
)
dot1xSuppEapolRespFramesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppEapolRespFramesTx.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xSuppEapolRespFramesTx.setReference("802.1X-2001 9.5.2, EAP Resp frames transmitted, 802.1X-2004 9.5.2, EAP Resp frames transmitted")
if mibBuilder.loadTexts:
    dot1xSuppEapolRespFramesTx.setDescription("The number of valid EAP Response frames (other than Resp/Id frames) that have been transmitted by this Supplicant.")
_Dot1xSuppEapolReqIdFramesRx_Type = Counter32
_Dot1xSuppEapolReqIdFramesRx_Object = MibTableColumn
dot1xSuppEapolReqIdFramesRx = _Dot1xSuppEapolReqIdFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 7),
    _Dot1xSuppEapolReqIdFramesRx_Type()
)
dot1xSuppEapolReqIdFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppEapolReqIdFramesRx.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xSuppEapolReqIdFramesRx.setReference("802.1X-2001 9.5.2, EAP Req/Id frames received, 802.1X-2004 9.5.2, EAP Req/Id frames received")
if mibBuilder.loadTexts:
    dot1xSuppEapolReqIdFramesRx.setDescription("The number of EAP Req/Id frames that have been received by this Supplicant.")
_Dot1xSuppEapolReqFramesRx_Type = Counter32
_Dot1xSuppEapolReqFramesRx_Object = MibTableColumn
dot1xSuppEapolReqFramesRx = _Dot1xSuppEapolReqFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 8),
    _Dot1xSuppEapolReqFramesRx_Type()
)
dot1xSuppEapolReqFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppEapolReqFramesRx.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xSuppEapolReqFramesRx.setReference("802.1X-2001 9.5.2, EAP Req frames received, 802.1X-2004 9.5.2, EAP Req frames received")
if mibBuilder.loadTexts:
    dot1xSuppEapolReqFramesRx.setDescription("The number of EAP Request frames (other than Rq/Id frames) that have been received by this Supplicant.")
_Dot1xSuppInvalidEapolFramesRx_Type = Counter32
_Dot1xSuppInvalidEapolFramesRx_Object = MibTableColumn
dot1xSuppInvalidEapolFramesRx = _Dot1xSuppInvalidEapolFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 9),
    _Dot1xSuppInvalidEapolFramesRx_Type()
)
dot1xSuppInvalidEapolFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppInvalidEapolFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppInvalidEapolFramesRx.setReference("802.1X-2001 9.5.2, Invalid EAPOL frames received, 802.1X-2004 9.5.2, Invalid EAPOL frames received")
if mibBuilder.loadTexts:
    dot1xSuppInvalidEapolFramesRx.setDescription("The number of EAPOL frames that have been received by this Supplicant in which the frame type is not recognized.")
_Dot1xSuppEapLengthErrorFramesRx_Type = Counter32
_Dot1xSuppEapLengthErrorFramesRx_Object = MibTableColumn
dot1xSuppEapLengthErrorFramesRx = _Dot1xSuppEapLengthErrorFramesRx_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 10),
    _Dot1xSuppEapLengthErrorFramesRx_Type()
)
dot1xSuppEapLengthErrorFramesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppEapLengthErrorFramesRx.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppEapLengthErrorFramesRx.setReference("802.1X-2001 9.5.2, EAP length error frames received, 802.1X-2004 9.5.2, EAP length error frames received")
if mibBuilder.loadTexts:
    dot1xSuppEapLengthErrorFramesRx.setDescription("The number of EAPOL frames that have been received by this Supplicant in which the Packet Body Length field (7.5.5) is invalid.")
_Dot1xSuppLastEapolFrameVersion_Type = Unsigned32
_Dot1xSuppLastEapolFrameVersion_Object = MibTableColumn
dot1xSuppLastEapolFrameVersion = _Dot1xSuppLastEapolFrameVersion_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 11),
    _Dot1xSuppLastEapolFrameVersion_Type()
)
dot1xSuppLastEapolFrameVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppLastEapolFrameVersion.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppLastEapolFrameVersion.setReference("802.1X-2001 9.5.2, Last EAPOL frame version, 802.1X-2004 9.5.2, Last EAPOL frame version")
if mibBuilder.loadTexts:
    dot1xSuppLastEapolFrameVersion.setDescription("The protocol version number carried in the most recently received EAPOL frame.")
_Dot1xSuppLastEapolFrameSource_Type = MacAddress
_Dot1xSuppLastEapolFrameSource_Object = MibTableColumn
dot1xSuppLastEapolFrameSource = _Dot1xSuppLastEapolFrameSource_Object(
    (1, 0, 8802, 1, 1, 1, 1, 3, 2, 1, 12),
    _Dot1xSuppLastEapolFrameSource_Type()
)
dot1xSuppLastEapolFrameSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1xSuppLastEapolFrameSource.setStatus("current")
if mibBuilder.loadTexts:
    dot1xSuppLastEapolFrameSource.setReference("802.1X-2001 9.5.2, Last EAPOL frame source, 802.1X-2004 9.5.2, Last EAPOL frame source")
if mibBuilder.loadTexts:
    dot1xSuppLastEapolFrameSource.setDescription("The source MAC address carried in the most recently received EAPOL frame.")
_Dot1xPaeConformance_ObjectIdentity = ObjectIdentity
dot1xPaeConformance = _Dot1xPaeConformance_ObjectIdentity(
    (1, 0, 8802, 1, 1, 1, 2)
)
_Dot1xPaeGroups_ObjectIdentity = ObjectIdentity
dot1xPaeGroups = _Dot1xPaeGroups_ObjectIdentity(
    (1, 0, 8802, 1, 1, 1, 2, 1)
)
_Dot1xPaeCompliances_ObjectIdentity = ObjectIdentity
dot1xPaeCompliances = _Dot1xPaeCompliances_ObjectIdentity(
    (1, 0, 8802, 1, 1, 1, 2, 2)
)

# Managed Objects groups

dot1xPaeSystemGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 1)
)
dot1xPaeSystemGroup.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xPaeSystemAuthControl"),
        ("IEEE8021-PAE-MIB", "dot1xPaePortProtocolVersion"),
        ("IEEE8021-PAE-MIB", "dot1xPaePortCapabilities"),
        ("IEEE8021-PAE-MIB", "dot1xPaePortInitialize"),
        ("IEEE8021-PAE-MIB", "dot1xPaePortReauthenticate"))
)
if mibBuilder.loadTexts:
    dot1xPaeSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaeSystemGroup.setDescription("A collection of objects providing system information about, and control over, a PAE.")

dot1xPaeAuthConfigGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 2)
)
dot1xPaeAuthConfigGroup.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xAuthPaeState"),
        ("IEEE8021-PAE-MIB", "dot1xAuthBackendAuthState"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAdminControlledDirections"),
        ("IEEE8021-PAE-MIB", "dot1xAuthOperControlledDirections"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthControlledPortStatus"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthControlledPortControl"),
        ("IEEE8021-PAE-MIB", "dot1xAuthQuietPeriod"),
        ("IEEE8021-PAE-MIB", "dot1xAuthTxPeriod"),
        ("IEEE8021-PAE-MIB", "dot1xAuthSuppTimeout"),
        ("IEEE8021-PAE-MIB", "dot1xAuthServerTimeout"),
        ("IEEE8021-PAE-MIB", "dot1xAuthMaxReq"),
        ("IEEE8021-PAE-MIB", "dot1xAuthReAuthPeriod"),
        ("IEEE8021-PAE-MIB", "dot1xAuthReAuthEnabled"),
        ("IEEE8021-PAE-MIB", "dot1xAuthKeyTxEnabled"))
)
if mibBuilder.loadTexts:
    dot1xPaeAuthConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xPaeAuthConfigGroup.setDescription("A collection of objects providing configuration information about an Authenticator PAE.")

dot1xPaeAuthStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 3)
)
dot1xPaeAuthStatsGroup.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xAuthEapolFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEapolFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEapolStartFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEapolLogoffFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEapolRespIdFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEapolRespFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEapolReqIdFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEapolReqFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthInvalidEapolFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEapLengthErrorFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthLastEapolFrameVersion"),
        ("IEEE8021-PAE-MIB", "dot1xAuthLastEapolFrameSource"))
)
if mibBuilder.loadTexts:
    dot1xPaeAuthStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaeAuthStatsGroup.setDescription("A collection of objects providing statistics about an Authenticator PAE.")

dot1xPaeAuthDiagGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 4)
)
dot1xPaeAuthDiagGroup.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xAuthEntersConnecting"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEapLogoffsWhileConnecting"),
        ("IEEE8021-PAE-MIB", "dot1xAuthEntersAuthenticating"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthSuccessWhileAuthenticating"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthTimeoutsWhileAuthenticating"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthFailWhileAuthenticating"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthReauthsWhileAuthenticating"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthEapStartsWhileAuthenticating"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthEapLogoffWhileAuthenticating"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthReauthsWhileAuthenticated"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthEapStartsWhileAuthenticated"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthEapLogoffWhileAuthenticated"),
        ("IEEE8021-PAE-MIB", "dot1xAuthBackendResponses"),
        ("IEEE8021-PAE-MIB", "dot1xAuthBackendAccessChallenges"),
        ("IEEE8021-PAE-MIB", "dot1xAuthBackendOtherRequestsToSupplicant"),
        ("IEEE8021-PAE-MIB", "dot1xAuthBackendNonNakResponsesFromSupplicant"),
        ("IEEE8021-PAE-MIB", "dot1xAuthBackendAuthSuccesses"),
        ("IEEE8021-PAE-MIB", "dot1xAuthBackendAuthFails"))
)
if mibBuilder.loadTexts:
    dot1xPaeAuthDiagGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xPaeAuthDiagGroup.setDescription("A collection of objects providing diagnostic statistics about an Authenticator PAE.")

dot1xPaeAuthSessionStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 5)
)
dot1xPaeAuthSessionStatsGroup.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xAuthSessionOctetsRx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthSessionOctetsTx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthSessionFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthSessionFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xAuthSessionId"),
        ("IEEE8021-PAE-MIB", "dot1xAuthSessionAuthenticMethod"),
        ("IEEE8021-PAE-MIB", "dot1xAuthSessionTime"),
        ("IEEE8021-PAE-MIB", "dot1xAuthSessionTerminateCause"),
        ("IEEE8021-PAE-MIB", "dot1xAuthSessionUserName"))
)
if mibBuilder.loadTexts:
    dot1xPaeAuthSessionStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaeAuthSessionStatsGroup.setDescription("A collection of objects providing statistics about the current, or last session for an Authenticator PAE.")

dot1xPaeSuppConfigGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 6)
)
dot1xPaeSuppConfigGroup.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xSuppPaeState"),
        ("IEEE8021-PAE-MIB", "dot1xSuppHeldPeriod"),
        ("IEEE8021-PAE-MIB", "dot1xSuppAuthPeriod"),
        ("IEEE8021-PAE-MIB", "dot1xSuppStartPeriod"),
        ("IEEE8021-PAE-MIB", "dot1xSuppMaxStart"))
)
if mibBuilder.loadTexts:
    dot1xPaeSuppConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaeSuppConfigGroup.setDescription("A collection of objects providing configuration information about a Supplicant PAE.")

dot1xPaeSuppStatsGroup = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 7)
)
dot1xPaeSuppStatsGroup.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xSuppEapolFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolStartFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolLogoffFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolRespIdFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolRespFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolReqIdFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolReqFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppInvalidEapolFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapLengthErrorFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppLastEapolFrameVersion"),
        ("IEEE8021-PAE-MIB", "dot1xSuppLastEapolFrameSource"))
)
if mibBuilder.loadTexts:
    dot1xPaeSuppStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    dot1xPaeSuppStatsGroup.setDescription("A collection of objects providing statistics about a Supplicant PAE.")

dot1xPaeAuthConfigGroup2 = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 8)
)
dot1xPaeAuthConfigGroup2.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xAuthPaeState"),
        ("IEEE8021-PAE-MIB", "dot1xAuthBackendAuthState"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAdminControlledDirections"),
        ("IEEE8021-PAE-MIB", "dot1xAuthOperControlledDirections"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthControlledPortStatus"),
        ("IEEE8021-PAE-MIB", "dot1xAuthAuthControlledPortControl"),
        ("IEEE8021-PAE-MIB", "dot1xAuthQuietPeriod"),
        ("IEEE8021-PAE-MIB", "dot1xAuthServerTimeout"),
        ("IEEE8021-PAE-MIB", "dot1xAuthReAuthPeriod"),
        ("IEEE8021-PAE-MIB", "dot1xAuthReAuthEnabled"),
        ("IEEE8021-PAE-MIB", "dot1xAuthKeyTxEnabled"))
)
if mibBuilder.loadTexts:
    dot1xPaeAuthConfigGroup2.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaeAuthConfigGroup2.setDescription("A collection of objects providing configuration information about an Authenticator PAE.")

dot1xPaeSuppConfigGroup2 = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 9)
)
dot1xPaeSuppConfigGroup2.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xSuppControlledPortStatus"),
        ("IEEE8021-PAE-MIB", "dot1xSuppAccessCtrlWithAuth"),
        ("IEEE8021-PAE-MIB", "dot1xSuppBackendState"))
)
if mibBuilder.loadTexts:
    dot1xPaeSuppConfigGroup2.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaeSuppConfigGroup2.setDescription("A collection of objects providing configuration information about a Supplicant PAE.")

dot1xPaeSuppStatsGroup2 = ObjectGroup(
    (1, 0, 8802, 1, 1, 1, 2, 1, 10)
)
dot1xPaeSuppStatsGroup2.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xSuppEapolFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolStartFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapolLogoffFramesTx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppInvalidEapolFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppEapLengthErrorFramesRx"),
        ("IEEE8021-PAE-MIB", "dot1xSuppLastEapolFrameVersion"),
        ("IEEE8021-PAE-MIB", "dot1xSuppLastEapolFrameSource"))
)
if mibBuilder.loadTexts:
    dot1xPaeSuppStatsGroup2.setStatus("current")
if mibBuilder.loadTexts:
    dot1xPaeSuppStatsGroup2.setDescription("A collection of objects providing statistics about a Supplicant PAE.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

dot1xPaeCompliance = ModuleCompliance(
    (1, 0, 8802, 1, 1, 1, 2, 2, 1)
)
dot1xPaeCompliance.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xPaeSystemGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeAuthConfigGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeAuthStatsGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeAuthDiagGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeAuthSessionStatsGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeSuppConfigGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeSuppStatsGroup"))
)
if mibBuilder.loadTexts:
    dot1xPaeCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    dot1xPaeCompliance.setDescription("The compliance statement for device support of Port Access Control.")

dot1xPaeCompliance2 = ModuleCompliance(
    (1, 0, 8802, 1, 1, 1, 2, 2, 2)
)
dot1xPaeCompliance2.setObjects(
      *(("IEEE8021-PAE-MIB", "dot1xPaeSystemGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeAuthConfigGroup2"),
        ("IEEE8021-PAE-MIB", "dot1xPaeAuthStatsGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeAuthSessionStatsGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeSuppConfigGroup"),
        ("IEEE8021-PAE-MIB", "dot1xPaeSuppStatsGroup2"),
        ("IEEE8021-PAE-MIB", "dot1xPaeSuppConfigGroup2"))
)
if mibBuilder.loadTexts:
    dot1xPaeCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    dot1xPaeCompliance2.setDescription("The compliance statement for device support of Port Access Control.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IEEE8021-PAE-MIB",
    **{"PaeControlledDirections": PaeControlledDirections,
       "PaeControlledPortStatus": PaeControlledPortStatus,
       "PaeControlledPortControl": PaeControlledPortControl,
       "ieee8021paeMIB": ieee8021paeMIB,
       "paeMIBObjects": paeMIBObjects,
       "dot1xPaeSystem": dot1xPaeSystem,
       "dot1xPaeSystemAuthControl": dot1xPaeSystemAuthControl,
       "dot1xPaePortTable": dot1xPaePortTable,
       "dot1xPaePortEntry": dot1xPaePortEntry,
       "dot1xPaePortNumber": dot1xPaePortNumber,
       "dot1xPaePortProtocolVersion": dot1xPaePortProtocolVersion,
       "dot1xPaePortCapabilities": dot1xPaePortCapabilities,
       "dot1xPaePortInitialize": dot1xPaePortInitialize,
       "dot1xPaePortReauthenticate": dot1xPaePortReauthenticate,
       "dot1xPaeAuthenticator": dot1xPaeAuthenticator,
       "dot1xAuthConfigTable": dot1xAuthConfigTable,
       "dot1xAuthConfigEntry": dot1xAuthConfigEntry,
       "dot1xAuthPaeState": dot1xAuthPaeState,
       "dot1xAuthBackendAuthState": dot1xAuthBackendAuthState,
       "dot1xAuthAdminControlledDirections": dot1xAuthAdminControlledDirections,
       "dot1xAuthOperControlledDirections": dot1xAuthOperControlledDirections,
       "dot1xAuthAuthControlledPortStatus": dot1xAuthAuthControlledPortStatus,
       "dot1xAuthAuthControlledPortControl": dot1xAuthAuthControlledPortControl,
       "dot1xAuthQuietPeriod": dot1xAuthQuietPeriod,
       "dot1xAuthTxPeriod": dot1xAuthTxPeriod,
       "dot1xAuthSuppTimeout": dot1xAuthSuppTimeout,
       "dot1xAuthServerTimeout": dot1xAuthServerTimeout,
       "dot1xAuthMaxReq": dot1xAuthMaxReq,
       "dot1xAuthReAuthPeriod": dot1xAuthReAuthPeriod,
       "dot1xAuthReAuthEnabled": dot1xAuthReAuthEnabled,
       "dot1xAuthKeyTxEnabled": dot1xAuthKeyTxEnabled,
       "dot1xAuthStatsTable": dot1xAuthStatsTable,
       "dot1xAuthStatsEntry": dot1xAuthStatsEntry,
       "dot1xAuthEapolFramesRx": dot1xAuthEapolFramesRx,
       "dot1xAuthEapolFramesTx": dot1xAuthEapolFramesTx,
       "dot1xAuthEapolStartFramesRx": dot1xAuthEapolStartFramesRx,
       "dot1xAuthEapolLogoffFramesRx": dot1xAuthEapolLogoffFramesRx,
       "dot1xAuthEapolRespIdFramesRx": dot1xAuthEapolRespIdFramesRx,
       "dot1xAuthEapolRespFramesRx": dot1xAuthEapolRespFramesRx,
       "dot1xAuthEapolReqIdFramesTx": dot1xAuthEapolReqIdFramesTx,
       "dot1xAuthEapolReqFramesTx": dot1xAuthEapolReqFramesTx,
       "dot1xAuthInvalidEapolFramesRx": dot1xAuthInvalidEapolFramesRx,
       "dot1xAuthEapLengthErrorFramesRx": dot1xAuthEapLengthErrorFramesRx,
       "dot1xAuthLastEapolFrameVersion": dot1xAuthLastEapolFrameVersion,
       "dot1xAuthLastEapolFrameSource": dot1xAuthLastEapolFrameSource,
       "dot1xAuthDiagTable": dot1xAuthDiagTable,
       "dot1xAuthDiagEntry": dot1xAuthDiagEntry,
       "dot1xAuthEntersConnecting": dot1xAuthEntersConnecting,
       "dot1xAuthEapLogoffsWhileConnecting": dot1xAuthEapLogoffsWhileConnecting,
       "dot1xAuthEntersAuthenticating": dot1xAuthEntersAuthenticating,
       "dot1xAuthAuthSuccessWhileAuthenticating": dot1xAuthAuthSuccessWhileAuthenticating,
       "dot1xAuthAuthTimeoutsWhileAuthenticating": dot1xAuthAuthTimeoutsWhileAuthenticating,
       "dot1xAuthAuthFailWhileAuthenticating": dot1xAuthAuthFailWhileAuthenticating,
       "dot1xAuthAuthReauthsWhileAuthenticating": dot1xAuthAuthReauthsWhileAuthenticating,
       "dot1xAuthAuthEapStartsWhileAuthenticating": dot1xAuthAuthEapStartsWhileAuthenticating,
       "dot1xAuthAuthEapLogoffWhileAuthenticating": dot1xAuthAuthEapLogoffWhileAuthenticating,
       "dot1xAuthAuthReauthsWhileAuthenticated": dot1xAuthAuthReauthsWhileAuthenticated,
       "dot1xAuthAuthEapStartsWhileAuthenticated": dot1xAuthAuthEapStartsWhileAuthenticated,
       "dot1xAuthAuthEapLogoffWhileAuthenticated": dot1xAuthAuthEapLogoffWhileAuthenticated,
       "dot1xAuthBackendResponses": dot1xAuthBackendResponses,
       "dot1xAuthBackendAccessChallenges": dot1xAuthBackendAccessChallenges,
       "dot1xAuthBackendOtherRequestsToSupplicant": dot1xAuthBackendOtherRequestsToSupplicant,
       "dot1xAuthBackendNonNakResponsesFromSupplicant": dot1xAuthBackendNonNakResponsesFromSupplicant,
       "dot1xAuthBackendAuthSuccesses": dot1xAuthBackendAuthSuccesses,
       "dot1xAuthBackendAuthFails": dot1xAuthBackendAuthFails,
       "dot1xAuthSessionStatsTable": dot1xAuthSessionStatsTable,
       "dot1xAuthSessionStatsEntry": dot1xAuthSessionStatsEntry,
       "dot1xAuthSessionOctetsRx": dot1xAuthSessionOctetsRx,
       "dot1xAuthSessionOctetsTx": dot1xAuthSessionOctetsTx,
       "dot1xAuthSessionFramesRx": dot1xAuthSessionFramesRx,
       "dot1xAuthSessionFramesTx": dot1xAuthSessionFramesTx,
       "dot1xAuthSessionId": dot1xAuthSessionId,
       "dot1xAuthSessionAuthenticMethod": dot1xAuthSessionAuthenticMethod,
       "dot1xAuthSessionTime": dot1xAuthSessionTime,
       "dot1xAuthSessionTerminateCause": dot1xAuthSessionTerminateCause,
       "dot1xAuthSessionUserName": dot1xAuthSessionUserName,
       "dot1xPaeSupplicant": dot1xPaeSupplicant,
       "dot1xSuppConfigTable": dot1xSuppConfigTable,
       "dot1xSuppConfigEntry": dot1xSuppConfigEntry,
       "dot1xSuppPaeState": dot1xSuppPaeState,
       "dot1xSuppHeldPeriod": dot1xSuppHeldPeriod,
       "dot1xSuppAuthPeriod": dot1xSuppAuthPeriod,
       "dot1xSuppStartPeriod": dot1xSuppStartPeriod,
       "dot1xSuppMaxStart": dot1xSuppMaxStart,
       "dot1xSuppControlledPortStatus": dot1xSuppControlledPortStatus,
       "dot1xSuppAccessCtrlWithAuth": dot1xSuppAccessCtrlWithAuth,
       "dot1xSuppBackendState": dot1xSuppBackendState,
       "dot1xSuppStatsTable": dot1xSuppStatsTable,
       "dot1xSuppStatsEntry": dot1xSuppStatsEntry,
       "dot1xSuppEapolFramesRx": dot1xSuppEapolFramesRx,
       "dot1xSuppEapolFramesTx": dot1xSuppEapolFramesTx,
       "dot1xSuppEapolStartFramesTx": dot1xSuppEapolStartFramesTx,
       "dot1xSuppEapolLogoffFramesTx": dot1xSuppEapolLogoffFramesTx,
       "dot1xSuppEapolRespIdFramesTx": dot1xSuppEapolRespIdFramesTx,
       "dot1xSuppEapolRespFramesTx": dot1xSuppEapolRespFramesTx,
       "dot1xSuppEapolReqIdFramesRx": dot1xSuppEapolReqIdFramesRx,
       "dot1xSuppEapolReqFramesRx": dot1xSuppEapolReqFramesRx,
       "dot1xSuppInvalidEapolFramesRx": dot1xSuppInvalidEapolFramesRx,
       "dot1xSuppEapLengthErrorFramesRx": dot1xSuppEapLengthErrorFramesRx,
       "dot1xSuppLastEapolFrameVersion": dot1xSuppLastEapolFrameVersion,
       "dot1xSuppLastEapolFrameSource": dot1xSuppLastEapolFrameSource,
       "dot1xPaeConformance": dot1xPaeConformance,
       "dot1xPaeGroups": dot1xPaeGroups,
       "dot1xPaeSystemGroup": dot1xPaeSystemGroup,
       "dot1xPaeAuthConfigGroup": dot1xPaeAuthConfigGroup,
       "dot1xPaeAuthStatsGroup": dot1xPaeAuthStatsGroup,
       "dot1xPaeAuthDiagGroup": dot1xPaeAuthDiagGroup,
       "dot1xPaeAuthSessionStatsGroup": dot1xPaeAuthSessionStatsGroup,
       "dot1xPaeSuppConfigGroup": dot1xPaeSuppConfigGroup,
       "dot1xPaeSuppStatsGroup": dot1xPaeSuppStatsGroup,
       "dot1xPaeAuthConfigGroup2": dot1xPaeAuthConfigGroup2,
       "dot1xPaeSuppConfigGroup2": dot1xPaeSuppConfigGroup2,
       "dot1xPaeSuppStatsGroup2": dot1xPaeSuppStatsGroup2,
       "dot1xPaeCompliances": dot1xPaeCompliances,
       "dot1xPaeCompliance": dot1xPaeCompliance,
       "dot1xPaeCompliance2": dot1xPaeCompliance2}
)
