# SNMP MIB module (CISCO-WIRELESS-P2P-BPI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WIRELESS-P2P-BPI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:22:26 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 PhysAddress,
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoWirelessP2pBpiMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 135)
)
if mibBuilder.loadTexts:
    ciscoWirelessP2pBpiMIB.setLastUpdated("9905181200Z")
if mibBuilder.loadTexts:
    ciscoWirelessP2pBpiMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoWirelessP2pBpiMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wireless@cisco.com")
if mibBuilder.loadTexts:
    ciscoWirelessP2pBpiMIB.setDescription("This is the MIB Module for the Baseline Privacy Interface (BPI) at Point to Point Wireless Radio Card. This is a specialization on the MCNS docsBpiMib for Cisco Wireless point to point communication links.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CwrBpiMIBObjects_ObjectIdentity = ObjectIdentity
cwrBpiMIBObjects = _CwrBpiMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1)
)
_CwrBpiRsObjects_ObjectIdentity = ObjectIdentity
cwrBpiRsObjects = _CwrBpiRsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1)
)
_CwrBpiRsBaseTable_Object = MibTable
cwrBpiRsBaseTable = _CwrBpiRsBaseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwrBpiRsBaseTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsBaseTable.setDescription("Describes the basic and authorization-related Baseline Privacy attributes of each Slave Radio interface.")
_CwrBpiRsBaseEntry_Object = MibTableRow
cwrBpiRsBaseEntry = _CwrBpiRsBaseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1)
)
cwrBpiRsBaseEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrBpiRsBaseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsBaseEntry.setDescription("An entry containing objects describing attributes of one Slave Radio interface. An entry in this table exists for each ifEntry with an ifType of ciscoWirelessP2P.")
_CwrBpiRsPrivacyEnable_Type = TruthValue
_CwrBpiRsPrivacyEnable_Object = MibTableColumn
cwrBpiRsPrivacyEnable = _CwrBpiRsPrivacyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 1),
    _CwrBpiRsPrivacyEnable_Type()
)
cwrBpiRsPrivacyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRsPrivacyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsPrivacyEnable.setDescription("This object identifies whether the Slave Radio is provisioned to use Encryption or not.")


class _CwrBpiRsPublicKey_Type(OctetString):
    """Custom type cwrBpiRsPublicKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 126),
    )


_CwrBpiRsPublicKey_Type.__name__ = "OctetString"
_CwrBpiRsPublicKey_Object = MibTableColumn
cwrBpiRsPublicKey = _CwrBpiRsPublicKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 2),
    _CwrBpiRsPublicKey_Type()
)
cwrBpiRsPublicKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsPublicKey.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsPublicKey.setDescription("Public key of the Radio Slave encoded as an ASN.1 SubjectPublicKeyInfo object as defined in the RSA Encryption Standard (PKCS #1) [RSA1].")


class _CwrBpiRsAuthState_Type(Integer32):
    """Custom type cwrBpiRsAuthState based on Integer32"""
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
        *(("start", 1),
          ("authWait", 2),
          ("authorized", 3),
          ("reauthWait", 4),
          ("authRejectWait", 5))
    )


_CwrBpiRsAuthState_Type.__name__ = "Integer32"
_CwrBpiRsAuthState_Object = MibTableColumn
cwrBpiRsAuthState = _CwrBpiRsAuthState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 3),
    _CwrBpiRsAuthState_Type()
)
cwrBpiRsAuthState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsAuthState.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthState.setDescription("The state of the Radio Slave authorization FSM. The start state indicates that FSM is in its initial state.")


class _CwrBpiRsAuthKeySequenceNumber_Type(Integer32):
    """Custom type cwrBpiRsAuthKeySequenceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CwrBpiRsAuthKeySequenceNumber_Type.__name__ = "Integer32"
_CwrBpiRsAuthKeySequenceNumber_Object = MibTableColumn
cwrBpiRsAuthKeySequenceNumber = _CwrBpiRsAuthKeySequenceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 4),
    _CwrBpiRsAuthKeySequenceNumber_Type()
)
cwrBpiRsAuthKeySequenceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsAuthKeySequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthKeySequenceNumber.setDescription("The authorization key sequence number for this FSM.")
_CwrBpiRsAuthExpires_Type = TimeInterval
_CwrBpiRsAuthExpires_Object = MibTableColumn
cwrBpiRsAuthExpires = _CwrBpiRsAuthExpires_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 5),
    _CwrBpiRsAuthExpires_Type()
)
cwrBpiRsAuthExpires.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsAuthExpires.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthExpires.setDescription("The number of seconds left before the current authorization for this FSM expires. If the Radio Slave does not have an active authorization, then this value is 0.")
_CwrBpiRsAuthReset_Type = TruthValue
_CwrBpiRsAuthReset_Object = MibTableColumn
cwrBpiRsAuthReset = _CwrBpiRsAuthReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 6),
    _CwrBpiRsAuthReset_Type()
)
cwrBpiRsAuthReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRsAuthReset.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthReset.setDescription("Setting this object to TRUE generates a Reauthorize event in the authorization FSM, as described in section 4.1.2.3.4 of the Baseline Privacy Interface Specification. Reading this object always returns FALSE.")


class _CwrBpiRsAuthGraceTime_Type(Integer32):
    """Custom type cwrBpiRsAuthGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )


_CwrBpiRsAuthGraceTime_Type.__name__ = "Integer32"
_CwrBpiRsAuthGraceTime_Object = MibTableColumn
cwrBpiRsAuthGraceTime = _CwrBpiRsAuthGraceTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 7),
    _CwrBpiRsAuthGraceTime_Type()
)
cwrBpiRsAuthGraceTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRsAuthGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrBpiRsAuthGraceTime.setDescription("Grace time for an authorization key. A Radio Slave is expected to start trying to get a new authorization key beginning AuthGraceTime seconds before the authorization key actually expires. The value of this object cannot be changed while the authorization state machine is running. NOTE: When installed in the field, this variable should NEVER be set below 300 which is the lower limit by standard. This variable accepts a wider range to facilitate testing.")


class _CwrBpiRsTEKGraceTime_Type(Integer32):
    """Custom type cwrBpiRsTEKGraceTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )


_CwrBpiRsTEKGraceTime_Type.__name__ = "Integer32"
_CwrBpiRsTEKGraceTime_Object = MibTableColumn
cwrBpiRsTEKGraceTime = _CwrBpiRsTEKGraceTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 8),
    _CwrBpiRsTEKGraceTime_Type()
)
cwrBpiRsTEKGraceTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRsTEKGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrBpiRsTEKGraceTime.setDescription("Grace time for a TEK. A Radio Slave is expected to start trying to get a new TEK beginning TEKGraceTime seconds before the TEK actually expires. The value of this object cannot be changed while the authorization state machine is running. NOTE: When installed in the field, this variable should NEVER be set below 300 which is the lower limit by standard. This variable accepts a wider range to facilitate testing.")


class _CwrBpiRsAuthWaitTimeout_Type(Integer32):
    """Custom type cwrBpiRsAuthWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 30),
    )


_CwrBpiRsAuthWaitTimeout_Type.__name__ = "Integer32"
_CwrBpiRsAuthWaitTimeout_Object = MibTableColumn
cwrBpiRsAuthWaitTimeout = _CwrBpiRsAuthWaitTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 9),
    _CwrBpiRsAuthWaitTimeout_Type()
)
cwrBpiRsAuthWaitTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRsAuthWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrBpiRsAuthWaitTimeout.setDescription("Authorize Wait Timeout. The value of this object cannot be changed while the authorization state machine is running.")


class _CwrBpiRsReauthWaitTimeout_Type(Integer32):
    """Custom type cwrBpiRsReauthWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 30),
    )


_CwrBpiRsReauthWaitTimeout_Type.__name__ = "Integer32"
_CwrBpiRsReauthWaitTimeout_Object = MibTableColumn
cwrBpiRsReauthWaitTimeout = _CwrBpiRsReauthWaitTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 10),
    _CwrBpiRsReauthWaitTimeout_Type()
)
cwrBpiRsReauthWaitTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRsReauthWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsReauthWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrBpiRsReauthWaitTimeout.setDescription("Reauthorize Wait Timeout in seconds. The value of this object cannot be changed while the authorization state machine is running.")


class _CwrBpiRsOpWaitTimeout_Type(Integer32):
    """Custom type cwrBpiRsOpWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CwrBpiRsOpWaitTimeout_Type.__name__ = "Integer32"
_CwrBpiRsOpWaitTimeout_Object = MibTableColumn
cwrBpiRsOpWaitTimeout = _CwrBpiRsOpWaitTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 11),
    _CwrBpiRsOpWaitTimeout_Type()
)
cwrBpiRsOpWaitTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRsOpWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsOpWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrBpiRsOpWaitTimeout.setDescription("Operational Wait Timeout in seconds. The value of this object cannot be changed while the authorization state machine is running.")


class _CwrBpiRsRekeyWaitTimeout_Type(Integer32):
    """Custom type cwrBpiRsRekeyWaitTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CwrBpiRsRekeyWaitTimeout_Type.__name__ = "Integer32"
_CwrBpiRsRekeyWaitTimeout_Object = MibTableColumn
cwrBpiRsRekeyWaitTimeout = _CwrBpiRsRekeyWaitTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 12),
    _CwrBpiRsRekeyWaitTimeout_Type()
)
cwrBpiRsRekeyWaitTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRsRekeyWaitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsRekeyWaitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrBpiRsRekeyWaitTimeout.setDescription("Rekey Wait Timeout in seconds. The value of this object cannot be changed while the authorization state machine is running.")
_CwrBpiRsAuthRequests_Type = Counter32
_CwrBpiRsAuthRequests_Object = MibTableColumn
cwrBpiRsAuthRequests = _CwrBpiRsAuthRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 13),
    _CwrBpiRsAuthRequests_Type()
)
cwrBpiRsAuthRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsAuthRequests.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthRequests.setDescription("Count of times the Radio Slave has transmitted an Authorization Request message.")
_CwrBpiRsAuthReplies_Type = Counter32
_CwrBpiRsAuthReplies_Object = MibTableColumn
cwrBpiRsAuthReplies = _CwrBpiRsAuthReplies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 14),
    _CwrBpiRsAuthReplies_Type()
)
cwrBpiRsAuthReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsAuthReplies.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthReplies.setDescription("Count of times the Radio Slave has received an Authorization Reply message.")
_CwrBpiRsAuthInvalids_Type = Counter32
_CwrBpiRsAuthInvalids_Object = MibTableColumn
cwrBpiRsAuthInvalids = _CwrBpiRsAuthInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 15),
    _CwrBpiRsAuthInvalids_Type()
)
cwrBpiRsAuthInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsAuthInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthInvalids.setDescription("Count of times the Radio Slave has received an Authorization Invalid message.")


class _CwrBpiRsAuthInvalidErrorCode_Type(Integer32):
    """Custom type cwrBpiRsAuthInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("noInformation", 0),
          ("unauthorizedSlave", 1),
          ("undefined", 2),
          ("unsolicited", 3),
          ("invalidKeySequence", 4),
          ("keyRequestAuthenticationFailure", 5))
    )


_CwrBpiRsAuthInvalidErrorCode_Type.__name__ = "Integer32"
_CwrBpiRsAuthInvalidErrorCode_Object = MibTableColumn
cwrBpiRsAuthInvalidErrorCode = _CwrBpiRsAuthInvalidErrorCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 16),
    _CwrBpiRsAuthInvalidErrorCode_Type()
)
cwrBpiRsAuthInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsAuthInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthInvalidErrorCode.setDescription("Error-Code in most recent Authorization Invalid message received by the Radio Slave. On bootup, this has value no-information(0). At all other times, this object reflects the error code received")
_CwrBpiRsAuthInvalidErrorString_Type = DisplayString
_CwrBpiRsAuthInvalidErrorString_Object = MibTableColumn
cwrBpiRsAuthInvalidErrorString = _CwrBpiRsAuthInvalidErrorString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 1, 1, 17),
    _CwrBpiRsAuthInvalidErrorString_Type()
)
cwrBpiRsAuthInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsAuthInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsAuthInvalidErrorString.setDescription("Display-String in most recent Authorization Invalid message received by the Radio Slave. This is a zero length string if no Authorization Invalid message has been received since reboot.")
_CwrBpiRsTEKTable_Object = MibTable
cwrBpiRsTEKTable = _CwrBpiRsTEKTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cwrBpiRsTEKTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKTable.setDescription("Describes the attributes of each Radio Slave Traffic Encryption Key (TEK) Service.")
_CwrBpiRsTEKEntry_Object = MibTableRow
cwrBpiRsTEKEntry = _CwrBpiRsTEKEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1)
)
cwrBpiRsTEKEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrBpiRsTEKEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKEntry.setDescription("An entry containing objects describing the TEK attributes of one instantiated TEK service. There will be one such entry for every Radio Slave of a P2P link.")
_CwrBpiRsTEKEncryptionNegotiated_Type = TruthValue
_CwrBpiRsTEKEncryptionNegotiated_Object = MibTableColumn
cwrBpiRsTEKEncryptionNegotiated = _CwrBpiRsTEKEncryptionNegotiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 1),
    _CwrBpiRsTEKEncryptionNegotiated_Type()
)
cwrBpiRsTEKEncryptionNegotiated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKEncryptionNegotiated.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKEncryptionNegotiated.setDescription("This identifies whether this TEK service is using encryption or not. Encryption may not be in use even though cwrBpiRsPrivacyEnable is provisioned. This is possible if the remote is not configured for privacy or it's not running an encryption capable image.")


class _CwrBpiRsTEKState_Type(Integer32):
    """Custom type cwrBpiRsTEKState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("start", 1),
          ("opWait", 2),
          ("opReauthWait", 3),
          ("operational", 4),
          ("rekeyWait", 5),
          ("rekeyReauthWait", 6))
    )


_CwrBpiRsTEKState_Type.__name__ = "Integer32"
_CwrBpiRsTEKState_Object = MibTableColumn
cwrBpiRsTEKState = _CwrBpiRsTEKState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 2),
    _CwrBpiRsTEKState_Type()
)
cwrBpiRsTEKState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKState.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKState.setDescription("The state of the indicated TEK FSM. The start(1) state indicates that FSM is in its initial state.")
_CwrBpiRsTEKExpiresOld_Type = TimeInterval
_CwrBpiRsTEKExpiresOld_Object = MibTableColumn
cwrBpiRsTEKExpiresOld = _CwrBpiRsTEKExpiresOld_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 3),
    _CwrBpiRsTEKExpiresOld_Type()
)
cwrBpiRsTEKExpiresOld.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKExpiresOld.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKExpiresOld.setDescription("The number of seconds left to expire for the oldest active key for this FSM. If this FSM has no active keys then this value will be zero.")
_CwrBpiRsTEKExpiresNew_Type = TimeInterval
_CwrBpiRsTEKExpiresNew_Object = MibTableColumn
cwrBpiRsTEKExpiresNew = _CwrBpiRsTEKExpiresNew_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 4),
    _CwrBpiRsTEKExpiresNew_Type()
)
cwrBpiRsTEKExpiresNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKExpiresNew.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKExpiresNew.setDescription("The number of seconds left to expire for the newest active key for this FSM. If this FSM has no active keys then this value will be zero.")
_CwrBpiRsTEKKeyRequests_Type = Counter32
_CwrBpiRsTEKKeyRequests_Object = MibTableColumn
cwrBpiRsTEKKeyRequests = _CwrBpiRsTEKKeyRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 5),
    _CwrBpiRsTEKKeyRequests_Type()
)
cwrBpiRsTEKKeyRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKKeyRequests.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKKeyRequests.setDescription("Count of times the this TEK Service has transmitted a Key Request message.")
_CwrBpiRsTEKKeyReplies_Type = Counter32
_CwrBpiRsTEKKeyReplies_Object = MibTableColumn
cwrBpiRsTEKKeyReplies = _CwrBpiRsTEKKeyReplies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 6),
    _CwrBpiRsTEKKeyReplies_Type()
)
cwrBpiRsTEKKeyReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKKeyReplies.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKKeyReplies.setDescription("Count of times this TEK Service has received a Key Reply message.")
_CwrBpiRsTEKInvalids_Type = Counter32
_CwrBpiRsTEKInvalids_Object = MibTableColumn
cwrBpiRsTEKInvalids = _CwrBpiRsTEKInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 7),
    _CwrBpiRsTEKInvalids_Type()
)
cwrBpiRsTEKInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKInvalids.setDescription("Count of times this TEK Service has received a TEK Invalid message.")
_CwrBpiRsTEKAuthPends_Type = Counter32
_CwrBpiRsTEKAuthPends_Object = MibTableColumn
cwrBpiRsTEKAuthPends = _CwrBpiRsTEKAuthPends_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 8),
    _CwrBpiRsTEKAuthPends_Type()
)
cwrBpiRsTEKAuthPends.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKAuthPends.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKAuthPends.setDescription("Count of times an Authorization Pending (Auth Pend) event occurred in this TEK Serivce FSM.")


class _CwrBpiRsTEKInvalidErrorCode_Type(Integer32):
    """Custom type cwrBpiRsTEKInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("noInformation", 0),
          ("unauthorizedSlave", 1),
          ("undefined", 2),
          ("unsolicited", 3),
          ("invalidKeySequence", 4),
          ("keyRequestAuthenticationFailure", 5))
    )


_CwrBpiRsTEKInvalidErrorCode_Type.__name__ = "Integer32"
_CwrBpiRsTEKInvalidErrorCode_Object = MibTableColumn
cwrBpiRsTEKInvalidErrorCode = _CwrBpiRsTEKInvalidErrorCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 9),
    _CwrBpiRsTEKInvalidErrorCode_Type()
)
cwrBpiRsTEKInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKInvalidErrorCode.setDescription("Error-Code in most recent TEK Invalid message received by this TEK service. On bootup, this has value no-information(0). At all other times, this object reflects the error code received")
_CwrBpiRsTEKInvalidErrorString_Type = DisplayString
_CwrBpiRsTEKInvalidErrorString_Object = MibTableColumn
cwrBpiRsTEKInvalidErrorString = _CwrBpiRsTEKInvalidErrorString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 1, 2, 1, 10),
    _CwrBpiRsTEKInvalidErrorString_Type()
)
cwrBpiRsTEKInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRsTEKInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsTEKInvalidErrorString.setDescription("Display-String in most recent TEK Invalid message received by this TEK Service. This is a zero length string if no TEK Invalid message has been received since this TEK Service was started.")
_CwrBpiRmObjects_ObjectIdentity = ObjectIdentity
cwrBpiRmObjects = _CwrBpiRmObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2)
)
_CwrBpiRmAuthTable_Object = MibTable
cwrBpiRmAuthTable = _CwrBpiRmAuthTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwrBpiRmAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthTable.setDescription("Describes the attributes of each Radio Master authorization association. The Radio master maintains one authorization association with each Baseline Privacy-enabled Radio Slave on each Radio Master MAC interface.")
_CwrBpiRmAuthEntry_Object = MibTableRow
cwrBpiRmAuthEntry = _CwrBpiRmAuthEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1)
)
cwrBpiRmAuthEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrBpiRmAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthEntry.setDescription("An entry containing objects describing attributes of one authorization association. The Radio master MUST create one entry per Radio Slave per MAC interface, based on the receipt of an Authorization Request message, and MUST not delete the entry before the Radio Slave authorization permanently expires.")
_CwrBpiRmAuthPrivacyEnable_Type = TruthValue
_CwrBpiRmAuthPrivacyEnable_Object = MibTableColumn
cwrBpiRmAuthPrivacyEnable = _CwrBpiRmAuthPrivacyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 1),
    _CwrBpiRmAuthPrivacyEnable_Type()
)
cwrBpiRmAuthPrivacyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRmAuthPrivacyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthPrivacyEnable.setDescription("This object identifies whether the Master Radio is provisioned to use Encryption or not.")


class _CwrBpiRmAuthRsPublicKey_Type(OctetString):
    """Custom type cwrBpiRmAuthRsPublicKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 126),
    )


_CwrBpiRmAuthRsPublicKey_Type.__name__ = "OctetString"
_CwrBpiRmAuthRsPublicKey_Object = MibTableColumn
cwrBpiRmAuthRsPublicKey = _CwrBpiRmAuthRsPublicKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 2),
    _CwrBpiRmAuthRsPublicKey_Type()
)
cwrBpiRmAuthRsPublicKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsPublicKey.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsPublicKey.setDescription("Public key of the Radio Slave encoded as an ASN.1 SubjectPublicKeyInfo object as defined in the RSA Encryption Standard (PKCS #1) [RSA1]. This is a zero-length string if the Radio Master does not retain the public key.")


class _CwrBpiRmAuthRsKeySequenceNumber_Type(Integer32):
    """Custom type cwrBpiRmAuthRsKeySequenceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CwrBpiRmAuthRsKeySequenceNumber_Type.__name__ = "Integer32"
_CwrBpiRmAuthRsKeySequenceNumber_Object = MibTableColumn
cwrBpiRmAuthRsKeySequenceNumber = _CwrBpiRmAuthRsKeySequenceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 3),
    _CwrBpiRmAuthRsKeySequenceNumber_Type()
)
cwrBpiRmAuthRsKeySequenceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsKeySequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsKeySequenceNumber.setDescription("The authorization key sequence number for this Radio Slave.")
_CwrBpiRmAuthRsExpires_Type = TimeInterval
_CwrBpiRmAuthRsExpires_Object = MibTableColumn
cwrBpiRmAuthRsExpires = _CwrBpiRmAuthRsExpires_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 4),
    _CwrBpiRmAuthRsExpires_Type()
)
cwrBpiRmAuthRsExpires.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsExpires.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsExpires.setDescription("The number of seconds left before the current authorization for this Radio Slave expires. If this Radio Slave does not have an active authorization, then the value is zero.")


class _CwrBpiRmAuthRsLifetime_Type(Integer32):
    """Custom type cwrBpiRmAuthRsLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6048000),
    )


_CwrBpiRmAuthRsLifetime_Type.__name__ = "Integer32"
_CwrBpiRmAuthRsLifetime_Object = MibTableColumn
cwrBpiRmAuthRsLifetime = _CwrBpiRmAuthRsLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 5),
    _CwrBpiRmAuthRsLifetime_Type()
)
cwrBpiRmAuthRsLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsLifetime.setDescription("Lifetime, in seconds, the Radio Master assigns to an authorization key for this Radio Slave. NOTE: When installed in the field, this variable should NEVER be set below 86400 which is the lower limit by standard. This variable accepts a wider range to facilitate testing.")
_CwrBpiRmAuthRsReset_Type = TruthValue
_CwrBpiRmAuthRsReset_Object = MibTableColumn
cwrBpiRmAuthRsReset = _CwrBpiRmAuthRsReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 6),
    _CwrBpiRmAuthRsReset_Type()
)
cwrBpiRmAuthRsReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsReset.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsReset.setDescription("Setting this object to True(1) causes the Radio Master to invalidate the current Radio Slave authorization key, to transmit an Authorization Invalid message to the Radio Slave, and to invalidate the unicast TEK associated with this Radio Slave authorization. Reading this object always returns False")
_CwrBpiRmAuthRsRequests_Type = Counter32
_CwrBpiRmAuthRsRequests_Object = MibTableColumn
cwrBpiRmAuthRsRequests = _CwrBpiRmAuthRsRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 7),
    _CwrBpiRmAuthRsRequests_Type()
)
cwrBpiRmAuthRsRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsRequests.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsRequests.setDescription("Count of times the Radio Master has received an Authorization Request message from this Radio Slave.")
_CwrBpiRmAuthRsReplies_Type = Counter32
_CwrBpiRmAuthRsReplies_Object = MibTableColumn
cwrBpiRmAuthRsReplies = _CwrBpiRmAuthRsReplies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 8),
    _CwrBpiRmAuthRsReplies_Type()
)
cwrBpiRmAuthRsReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsReplies.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsReplies.setDescription("Count of times the Radio master has transmitted an Authorization Reply message to this Radio Slave.")
_CwrBpiRmAuthRsInvalids_Type = Counter32
_CwrBpiRmAuthRsInvalids_Object = MibTableColumn
cwrBpiRmAuthRsInvalids = _CwrBpiRmAuthRsInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 9),
    _CwrBpiRmAuthRsInvalids_Type()
)
cwrBpiRmAuthRsInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthRsInvalids.setDescription("Count of times the Radio Master has transmitted an Authorization Invalid message to this Radio Slave.")


class _CwrBpiRmAuthInvalidErrorCode_Type(Integer32):
    """Custom type cwrBpiRmAuthInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("noInformation", 0),
          ("unauthorizedSlave", 1),
          ("undefined", 2),
          ("unsolicited", 3),
          ("invalidKeySequence", 4),
          ("keyRequestAuthenticationFailure", 5))
    )


_CwrBpiRmAuthInvalidErrorCode_Type.__name__ = "Integer32"
_CwrBpiRmAuthInvalidErrorCode_Object = MibTableColumn
cwrBpiRmAuthInvalidErrorCode = _CwrBpiRmAuthInvalidErrorCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 10),
    _CwrBpiRmAuthInvalidErrorCode_Type()
)
cwrBpiRmAuthInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmAuthInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthInvalidErrorCode.setDescription("Error-Code in most recent Authorization Invalid message transmitted to the Radio Slave. On bootup, this has value no-information(0). At all other times, this object reflects the error code transmitted")
_CwrBpiRmAuthInvalidErrorString_Type = DisplayString
_CwrBpiRmAuthInvalidErrorString_Object = MibTableColumn
cwrBpiRmAuthInvalidErrorString = _CwrBpiRmAuthInvalidErrorString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 1, 1, 11),
    _CwrBpiRmAuthInvalidErrorString_Type()
)
cwrBpiRmAuthInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmAuthInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmAuthInvalidErrorString.setDescription("Display-String in most recent Authorization Invalid message transmitted to the Radio Slave. This is a zero length string if no Authorization Invalid message has been transmitted to the Radio Slave.")
_CwrBpiRmTEKTable_Object = MibTable
cwrBpiRmTEKTable = _CwrBpiRmTEKTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cwrBpiRmTEKTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKTable.setDescription("Describes the attributes of each Radio Slave Traffic Encryption Key (TEK) association. The Radio master maintains one TEK association for the Radio Slave.")
_CwrBpiRmTEKEntry_Object = MibTableRow
cwrBpiRmTEKEntry = _CwrBpiRmTEKEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1)
)
cwrBpiRmTEKEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrBpiRmTEKEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKEntry.setDescription("An entry containing objects describing attributes of one TEK service on a particular Radio Master MAC interface. The Radio Master MUST create one entry per TEK Service per MAC interface, based on the receipt of an Key Request message, and MUST not delete the entry before the Radio Slave authorization for that TEK Service permanently expires.")
_CwrBpiRmTEKEncryptionNegotiated_Type = TruthValue
_CwrBpiRmTEKEncryptionNegotiated_Object = MibTableColumn
cwrBpiRmTEKEncryptionNegotiated = _CwrBpiRmTEKEncryptionNegotiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 1),
    _CwrBpiRmTEKEncryptionNegotiated_Type()
)
cwrBpiRmTEKEncryptionNegotiated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmTEKEncryptionNegotiated.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKEncryptionNegotiated.setDescription("This identifies whether this TEK service is using encryption or not. Encryption may not be in use even though cwrBpiRmAuthPrivacyEnable is provisioned. This is possible if the master is not configured for privacy or it's not running an encryption capable image.")


class _CwrBpiRmTEKLifetime_Type(Integer32):
    """Custom type cwrBpiRmTEKLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 604800),
    )


_CwrBpiRmTEKLifetime_Type.__name__ = "Integer32"
_CwrBpiRmTEKLifetime_Object = MibTableColumn
cwrBpiRmTEKLifetime = _CwrBpiRmTEKLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 2),
    _CwrBpiRmTEKLifetime_Type()
)
cwrBpiRmTEKLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRmTEKLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrBpiRmTEKLifetime.setDescription("Lifetime, in seconds, the Radio Master assigns to keys for this TEK association. NOTE: When installed in the field, this variable should NEVER be set below 1800 which is the lower limit by standard. This variable accepts a wider range to facilitate testing.")
_CwrBpiRmTEKExpiresOld_Type = TimeInterval
_CwrBpiRmTEKExpiresOld_Object = MibTableColumn
cwrBpiRmTEKExpiresOld = _CwrBpiRmTEKExpiresOld_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 3),
    _CwrBpiRmTEKExpiresOld_Type()
)
cwrBpiRmTEKExpiresOld.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmTEKExpiresOld.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKExpiresOld.setDescription("The number of seconds left to expire for the oldest active key for this TEK association. If this TEK associateion has no active key then the value will be zero.")
_CwrBpiRmTEKExpiresNew_Type = TimeInterval
_CwrBpiRmTEKExpiresNew_Object = MibTableColumn
cwrBpiRmTEKExpiresNew = _CwrBpiRmTEKExpiresNew_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 4),
    _CwrBpiRmTEKExpiresNew_Type()
)
cwrBpiRmTEKExpiresNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmTEKExpiresNew.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKExpiresNew.setDescription("The number of seconds left to expire for the newest active key for this TEK association. If this TEK association has no active keys then this value will be zero.")
_CwrBpiRmTEKReset_Type = TruthValue
_CwrBpiRmTEKReset_Object = MibTableColumn
cwrBpiRmTEKReset = _CwrBpiRmTEKReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 5),
    _CwrBpiRmTEKReset_Type()
)
cwrBpiRmTEKReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBpiRmTEKReset.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKReset.setDescription("Setting this object to TRUE causes the Radio Master to invalidate the current active TEK(s) (plural due to key transition periods), and to generate a new TEK. Reading this object always returns FALSE.")
_CwrBpiRmKeyRequests_Type = Counter32
_CwrBpiRmKeyRequests_Object = MibTableColumn
cwrBpiRmKeyRequests = _CwrBpiRmKeyRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 6),
    _CwrBpiRmKeyRequests_Type()
)
cwrBpiRmKeyRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmKeyRequests.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmKeyRequests.setDescription("Count of times the Radio Master has received a Key Request message.")
_CwrBpiRmKeyReplies_Type = Counter32
_CwrBpiRmKeyReplies_Object = MibTableColumn
cwrBpiRmKeyReplies = _CwrBpiRmKeyReplies_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 7),
    _CwrBpiRmKeyReplies_Type()
)
cwrBpiRmKeyReplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmKeyReplies.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmKeyReplies.setDescription("Count of times the Radio master has transmitted a Key Reply message.")
_CwrBpiRmTEKInvalids_Type = Counter32
_CwrBpiRmTEKInvalids_Object = MibTableColumn
cwrBpiRmTEKInvalids = _CwrBpiRmTEKInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 8),
    _CwrBpiRmTEKInvalids_Type()
)
cwrBpiRmTEKInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmTEKInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKInvalids.setDescription("Count of times the Radio Master has transmitted a TEK Invalid message.")


class _CwrBpiRmTEKInvalidErrorCode_Type(Integer32):
    """Custom type cwrBpiRmTEKInvalidErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("noInformation", 0),
          ("unauthorizedSlave", 1),
          ("undefined", 2),
          ("unsolicited", 3),
          ("invalidKeySequence", 4),
          ("keyRequestAuthenticationFailure", 5))
    )


_CwrBpiRmTEKInvalidErrorCode_Type.__name__ = "Integer32"
_CwrBpiRmTEKInvalidErrorCode_Object = MibTableColumn
cwrBpiRmTEKInvalidErrorCode = _CwrBpiRmTEKInvalidErrorCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 9),
    _CwrBpiRmTEKInvalidErrorCode_Type()
)
cwrBpiRmTEKInvalidErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmTEKInvalidErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKInvalidErrorCode.setDescription("Error-Code in most recent TEK Invalid message sent in association with this TEK service. On bootup, this has value no-information(0). At all other times, this object reflects the error code received")
_CwrBpiRmTEKInvalidErrorString_Type = DisplayString
_CwrBpiRmTEKInvalidErrorString_Object = MibTableColumn
cwrBpiRmTEKInvalidErrorString = _CwrBpiRmTEKInvalidErrorString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 1, 2, 2, 1, 10),
    _CwrBpiRmTEKInvalidErrorString_Type()
)
cwrBpiRmTEKInvalidErrorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBpiRmTEKInvalidErrorString.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmTEKInvalidErrorString.setDescription("Display-String in the most recent TEK Invalid message sent in ssociation with this BPI TEK service. This is a zero length string if no TEK Invalid message has been received since reboot.")
_CwrBpiNotification_ObjectIdentity = ObjectIdentity
cwrBpiNotification = _CwrBpiNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 2)
)
_CwrBpiConformance_ObjectIdentity = ObjectIdentity
cwrBpiConformance = _CwrBpiConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 3)
)
_CwrBpiCompliances_ObjectIdentity = ObjectIdentity
cwrBpiCompliances = _CwrBpiCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 3, 1)
)
_CwrBpiGroups_ObjectIdentity = ObjectIdentity
cwrBpiGroups = _CwrBpiGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 3, 2)
)

# Managed Objects groups

cwrBpiRsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 3, 2, 1)
)
cwrBpiRsGroup.setObjects(
      *(("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsPrivacyEnable"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsPublicKey"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthState"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthKeySequenceNumber"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthExpires"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthReset"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthGraceTime"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKGraceTime"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthWaitTimeout"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsReauthWaitTimeout"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsOpWaitTimeout"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsRekeyWaitTimeout"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthRequests"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthReplies"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthInvalids"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthInvalidErrorCode"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsAuthInvalidErrorString"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKEncryptionNegotiated"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKState"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKExpiresOld"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKExpiresNew"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKKeyRequests"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKKeyReplies"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKInvalids"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKAuthPends"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKInvalidErrorCode"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsTEKInvalidErrorString"))
)
if mibBuilder.loadTexts:
    cwrBpiRsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRsGroup.setDescription("A collection of objects providing Radio Slave BPI status and control.")

cwrBpiRmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 3, 2, 2)
)
cwrBpiRmGroup.setObjects(
      *(("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthPrivacyEnable"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthRsPublicKey"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthRsKeySequenceNumber"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthRsExpires"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthRsLifetime"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthRsReset"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthRsRequests"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthRsReplies"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthRsInvalids"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthInvalidErrorCode"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmAuthInvalidErrorString"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmTEKEncryptionNegotiated"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmTEKLifetime"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmTEKExpiresOld"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmTEKExpiresNew"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmTEKReset"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmKeyRequests"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmKeyReplies"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmTEKInvalids"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmTEKInvalidErrorCode"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmTEKInvalidErrorString"))
)
if mibBuilder.loadTexts:
    cwrBpiRmGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrBpiRmGroup.setDescription("A collection of objects providing Radio Master BPI status and control.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwrBpiBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 135, 3, 1, 1)
)
cwrBpiBasicCompliance.setObjects(
      *(("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRsGroup"),
        ("CISCO-WIRELESS-P2P-BPI-MIB", "cwrBpiRmGroup"))
)
if mibBuilder.loadTexts:
    cwrBpiBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrBpiBasicCompliance.setDescription("The compliance statement for devices which implement the Cisco Wireless Radio point to point Baseline Privacy Interface.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WIRELESS-P2P-BPI-MIB",
    **{"ciscoWirelessP2pBpiMIB": ciscoWirelessP2pBpiMIB,
       "cwrBpiMIBObjects": cwrBpiMIBObjects,
       "cwrBpiRsObjects": cwrBpiRsObjects,
       "cwrBpiRsBaseTable": cwrBpiRsBaseTable,
       "cwrBpiRsBaseEntry": cwrBpiRsBaseEntry,
       "cwrBpiRsPrivacyEnable": cwrBpiRsPrivacyEnable,
       "cwrBpiRsPublicKey": cwrBpiRsPublicKey,
       "cwrBpiRsAuthState": cwrBpiRsAuthState,
       "cwrBpiRsAuthKeySequenceNumber": cwrBpiRsAuthKeySequenceNumber,
       "cwrBpiRsAuthExpires": cwrBpiRsAuthExpires,
       "cwrBpiRsAuthReset": cwrBpiRsAuthReset,
       "cwrBpiRsAuthGraceTime": cwrBpiRsAuthGraceTime,
       "cwrBpiRsTEKGraceTime": cwrBpiRsTEKGraceTime,
       "cwrBpiRsAuthWaitTimeout": cwrBpiRsAuthWaitTimeout,
       "cwrBpiRsReauthWaitTimeout": cwrBpiRsReauthWaitTimeout,
       "cwrBpiRsOpWaitTimeout": cwrBpiRsOpWaitTimeout,
       "cwrBpiRsRekeyWaitTimeout": cwrBpiRsRekeyWaitTimeout,
       "cwrBpiRsAuthRequests": cwrBpiRsAuthRequests,
       "cwrBpiRsAuthReplies": cwrBpiRsAuthReplies,
       "cwrBpiRsAuthInvalids": cwrBpiRsAuthInvalids,
       "cwrBpiRsAuthInvalidErrorCode": cwrBpiRsAuthInvalidErrorCode,
       "cwrBpiRsAuthInvalidErrorString": cwrBpiRsAuthInvalidErrorString,
       "cwrBpiRsTEKTable": cwrBpiRsTEKTable,
       "cwrBpiRsTEKEntry": cwrBpiRsTEKEntry,
       "cwrBpiRsTEKEncryptionNegotiated": cwrBpiRsTEKEncryptionNegotiated,
       "cwrBpiRsTEKState": cwrBpiRsTEKState,
       "cwrBpiRsTEKExpiresOld": cwrBpiRsTEKExpiresOld,
       "cwrBpiRsTEKExpiresNew": cwrBpiRsTEKExpiresNew,
       "cwrBpiRsTEKKeyRequests": cwrBpiRsTEKKeyRequests,
       "cwrBpiRsTEKKeyReplies": cwrBpiRsTEKKeyReplies,
       "cwrBpiRsTEKInvalids": cwrBpiRsTEKInvalids,
       "cwrBpiRsTEKAuthPends": cwrBpiRsTEKAuthPends,
       "cwrBpiRsTEKInvalidErrorCode": cwrBpiRsTEKInvalidErrorCode,
       "cwrBpiRsTEKInvalidErrorString": cwrBpiRsTEKInvalidErrorString,
       "cwrBpiRmObjects": cwrBpiRmObjects,
       "cwrBpiRmAuthTable": cwrBpiRmAuthTable,
       "cwrBpiRmAuthEntry": cwrBpiRmAuthEntry,
       "cwrBpiRmAuthPrivacyEnable": cwrBpiRmAuthPrivacyEnable,
       "cwrBpiRmAuthRsPublicKey": cwrBpiRmAuthRsPublicKey,
       "cwrBpiRmAuthRsKeySequenceNumber": cwrBpiRmAuthRsKeySequenceNumber,
       "cwrBpiRmAuthRsExpires": cwrBpiRmAuthRsExpires,
       "cwrBpiRmAuthRsLifetime": cwrBpiRmAuthRsLifetime,
       "cwrBpiRmAuthRsReset": cwrBpiRmAuthRsReset,
       "cwrBpiRmAuthRsRequests": cwrBpiRmAuthRsRequests,
       "cwrBpiRmAuthRsReplies": cwrBpiRmAuthRsReplies,
       "cwrBpiRmAuthRsInvalids": cwrBpiRmAuthRsInvalids,
       "cwrBpiRmAuthInvalidErrorCode": cwrBpiRmAuthInvalidErrorCode,
       "cwrBpiRmAuthInvalidErrorString": cwrBpiRmAuthInvalidErrorString,
       "cwrBpiRmTEKTable": cwrBpiRmTEKTable,
       "cwrBpiRmTEKEntry": cwrBpiRmTEKEntry,
       "cwrBpiRmTEKEncryptionNegotiated": cwrBpiRmTEKEncryptionNegotiated,
       "cwrBpiRmTEKLifetime": cwrBpiRmTEKLifetime,
       "cwrBpiRmTEKExpiresOld": cwrBpiRmTEKExpiresOld,
       "cwrBpiRmTEKExpiresNew": cwrBpiRmTEKExpiresNew,
       "cwrBpiRmTEKReset": cwrBpiRmTEKReset,
       "cwrBpiRmKeyRequests": cwrBpiRmKeyRequests,
       "cwrBpiRmKeyReplies": cwrBpiRmKeyReplies,
       "cwrBpiRmTEKInvalids": cwrBpiRmTEKInvalids,
       "cwrBpiRmTEKInvalidErrorCode": cwrBpiRmTEKInvalidErrorCode,
       "cwrBpiRmTEKInvalidErrorString": cwrBpiRmTEKInvalidErrorString,
       "cwrBpiNotification": cwrBpiNotification,
       "cwrBpiConformance": cwrBpiConformance,
       "cwrBpiCompliances": cwrBpiCompliances,
       "cwrBpiBasicCompliance": cwrBpiBasicCompliance,
       "cwrBpiGroups": cwrBpiGroups,
       "cwrBpiRsGroup": cwrBpiRsGroup,
       "cwrBpiRmGroup": cwrBpiRmGroup}
)
