# SNMP MIB module (CISCO-TRUSTSEC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TRUSTSEC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:05 2026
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

(CtsAcsAuthorityIdentity,
 CtsCredentialRecordType,
 CtsGenerationId,
 CtsPasswordEncryptionType,
 CtsSecurityGroupTag) = mibBuilder.importSymbols(
    "CISCO-TRUSTSEC-TC-MIB",
    "CtsAcsAuthorityIdentity",
    "CtsCredentialRecordType",
    "CtsGenerationId",
    "CtsPasswordEncryptionType",
    "CtsSecurityGroupTag")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoTrustSecMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730)
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIB.setRevisions(
        ("2014-01-30 00:00",
         "2012-09-26 00:00",
         "2011-03-15 00:00",
         "2010-09-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTrustSecMIB.setLastUpdated("201401300000Z")
if mibBuilder.loadTexts:
    ciscoTrustSecMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTrustSecMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTrustSecMIB.setDescription("This MIB module is for the configuration of a network device on the Cisco Trusted Security (TrustSec) system. TrustSec secures a network fabric by authenticating and authorizing each device connecting to the network, allowing for the encryption, authentication and replay protection of data traffic on a hop by hop basis. Glossary : TrustSec - Cisco Trusted Security EAP-FAST - Extensible Authentication Protocol-Flexible Authentication via Secure Tunneling (RFC 4851) PAC - Protected Access Credential A credential dynamically downloaded from the Access Control Server. ACS - Access Control Server SGT - Security Group Tag A tag identifying its source, assigned to a packet on ingress to a TrustSec cloud, and used to determine security and other policy to be applied to it along its path through the cloud.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoTrustSecMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoTrustSecMIBNotifs = _CiscoTrustSecMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 0)
)
_CiscoTrustSecMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTrustSecMIBObjects = _CiscoTrustSecMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1)
)
_CtsCacheObjects_ObjectIdentity = ObjectIdentity
ctsCacheObjects = _CtsCacheObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 1)
)
_CtsCacheEnabled_Type = TruthValue
_CtsCacheEnabled_Object = MibScalar
ctsCacheEnabled = _CtsCacheEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 1, 1),
    _CtsCacheEnabled_Type()
)
ctsCacheEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCacheEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsCacheEnabled.setDescription("This object specifies if the TrustSec cache is enabled in the system.")
_CtsCacheNvStorage_Type = SnmpAdminString
_CtsCacheNvStorage_Object = MibScalar
ctsCacheNvStorage = _CtsCacheNvStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 1, 2),
    _CtsCacheNvStorage_Type()
)
ctsCacheNvStorage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCacheNvStorage.setStatus("current")
if mibBuilder.loadTexts:
    ctsCacheNvStorage.setDescription("The object specifies the location on the device where TrustSec cache files will be created. The location may be specified in <device>:[directory] format, where <device> can be (but not limited to): bootdisk:, disk0:, disk1:. A zero length string for this object indicates that no location has been configured and system will decide the location of TrustSec cache files.")


class _CtsCacheClear_Type(Integer32):
    """Custom type ctsCacheClear based on Integer32"""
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
        *(("none", 1),
          ("all", 2),
          ("authzPolicies", 3),
          ("authzPoliciesPeer", 4),
          ("authzPoliciesSgt", 5),
          ("environmentData", 6),
          ("interfaceController", 7))
    )


_CtsCacheClear_Type.__name__ = "Integer32"
_CtsCacheClear_Object = MibScalar
ctsCacheClear = _CtsCacheClear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 1, 3),
    _CtsCacheClear_Type()
)
ctsCacheClear.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCacheClear.setStatus("current")
if mibBuilder.loadTexts:
    ctsCacheClear.setDescription("This object allows user to clear the cache files for Cisco Trusted Security feature on this device. When read, this object always returns the value 'none'. 'none' - No operation. 'all' - Clear all the cached information 'authzPolicies' - Clear all the cached authorization policies. 'authzPoliciesPeer' - Clear the cached peer authorization policies. 'authzPoliciesSgt' - Clear the cached SGT authorization policies. 'environmentData' - Clear the cached environment data 'interfaceController' - Clear the cached interface controller data.")
_CtsSgtObjects_ObjectIdentity = ObjectIdentity
ctsSgtObjects = _CtsSgtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 2)
)
_CtsSecurityGroupTagId_Type = CtsSecurityGroupTag
_CtsSecurityGroupTagId_Object = MibScalar
ctsSecurityGroupTagId = _CtsSecurityGroupTagId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 2, 1),
    _CtsSecurityGroupTagId_Type()
)
ctsSecurityGroupTagId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsSecurityGroupTagId.setStatus("current")
if mibBuilder.loadTexts:
    ctsSecurityGroupTagId.setDescription("This object allows user to specify the SGT for the packets originating from this device. A value of zero for this object indicates that no SGT has been configured.")


class _CtsSgtAssignmentMethod_Type(Integer32):
    """Custom type ctsSgtAssignmentMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ingress", 2),
          ("egress", 3))
    )


_CtsSgtAssignmentMethod_Type.__name__ = "Integer32"
_CtsSgtAssignmentMethod_Object = MibScalar
ctsSgtAssignmentMethod = _CtsSgtAssignmentMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 2, 2),
    _CtsSgtAssignmentMethod_Type()
)
ctsSgtAssignmentMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsSgtAssignmentMethod.setStatus("current")
if mibBuilder.loadTexts:
    ctsSgtAssignmentMethod.setDescription("This object specifies the method used for assignment of TrustSec SGT for the line cards without TrustSec tagging capability. 'none' - assignment of TrustSec SGT is not enabled. 'ingress' - 'ingress' method is used for the assignment of TrustSec SGT. 'egress' - 'egress' method is used for the assignment of TrustSec SGT.")
_CtsCredentialObjects_ObjectIdentity = ObjectIdentity
ctsCredentialObjects = _CtsCredentialObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3)
)
_CtsDeviceId_Type = SnmpAdminString
_CtsDeviceId_Object = MibScalar
ctsDeviceId = _CtsDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 1),
    _CtsDeviceId_Type()
)
ctsDeviceId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    ctsDeviceId.setDescription("This object allows user to specify the identifier for the device. This identifier and the device password (specified by ctsDevicePassword) are used together by the Cisco Trusted Security feature for authenticating the device. The value of this object must be set in the same PDU as ctsDevicePasswordType and ctsDevicePassword. The object may not be set to a zero length string. The system will return a zero length string for this object either when there is no value configured for this object or TrustSec credentials for the device have been cleared by setting ctsCredentialsClearAll to 'true'.")
_CtsDevicePasswordType_Type = CtsPasswordEncryptionType
_CtsDevicePasswordType_Object = MibScalar
ctsDevicePasswordType = _CtsDevicePasswordType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 2),
    _CtsDevicePasswordType_Type()
)
ctsDevicePasswordType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsDevicePasswordType.setStatus("current")
if mibBuilder.loadTexts:
    ctsDevicePasswordType.setDescription("This object specifies the type of encryption employed to encrypt password in ctsDevicePassword object. Value for this object must be specified as 'clearText', 'typeSix' or 'typeSeven' in order to configure the password in ctsDevicePassword. The value of this object must be set in the same PDU as ctsDevicePassword and ctsDeviceId. When read, value of this object must be 'none' if ctsDevicePassword is a zero length string. The value of this object may not be set to 'none' or 'other'.")
_CtsDevicePassword_Type = SnmpAdminString
_CtsDevicePassword_Object = MibScalar
ctsDevicePassword = _CtsDevicePassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 3),
    _CtsDevicePassword_Type()
)
ctsDevicePassword.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsDevicePassword.setStatus("current")
if mibBuilder.loadTexts:
    ctsDevicePassword.setDescription("This object allows user to specify the password for the device. This password and the device identifier (specified by ctsDeviceId) are used together by the Cisco Trusted Security feature for authenticating the device. The value of this object must be set in the same PDU as ctsDevicePasswordType and ctsDeviceId. The object may not be set to a zero length string. When read, this object always returns the value of a zero-length octet string.")


class _CtsKeystoreType_Type(Integer32):
    """Custom type ctsKeystoreType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("hardwareKeystore", 1),
          ("softwareEmulation", 2))
    )


_CtsKeystoreType_Type.__name__ = "Integer32"
_CtsKeystoreType_Object = MibScalar
ctsKeystoreType = _CtsKeystoreType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 4),
    _CtsKeystoreType_Type()
)
ctsKeystoreType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystoreType.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystoreType.setDescription("This object indicates the type of keystore employed by the device. 'hardwareKeystore' - Keystore functionality is implemented in hardware. 'softwareEmulation' - Keystore functionality is emulated in software.")
_CtsKeystoreFwVersion_Type = SnmpAdminString
_CtsKeystoreFwVersion_Object = MibScalar
ctsKeystoreFwVersion = _CtsKeystoreFwVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 5),
    _CtsKeystoreFwVersion_Type()
)
ctsKeystoreFwVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystoreFwVersion.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystoreFwVersion.setDescription("This object indicates the firmware version of the hardware keystore. This object is only instantiated when the value of ctsKeystoreType is 'hardwareKeystore'.")
_CtsKeystoreFwAlerts_Type = Counter32
_CtsKeystoreFwAlerts_Object = MibScalar
ctsKeystoreFwAlerts = _CtsKeystoreFwAlerts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 6),
    _CtsKeystoreFwAlerts_Type()
)
ctsKeystoreFwAlerts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystoreFwAlerts.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystoreFwAlerts.setDescription("This object indicates the number of hardware keystore alerts that occurred. This object is only instantiated when the value of ctsKeystoreType is 'hardwareKeystore'.")
_CtsKeystoreFwResets_Type = Counter32
_CtsKeystoreFwResets_Object = MibScalar
ctsKeystoreFwResets = _CtsKeystoreFwResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 7),
    _CtsKeystoreFwResets_Type()
)
ctsKeystoreFwResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystoreFwResets.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystoreFwResets.setDescription("This object indicates the number of times the keystore firmware was reset. This object is only instantiated when the value of ctsKeystoreType is 'hardwareKeystore'.")
_CtsKeystoreRxTimeouts_Type = Counter32
_CtsKeystoreRxTimeouts_Object = MibScalar
ctsKeystoreRxTimeouts = _CtsKeystoreRxTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 8),
    _CtsKeystoreRxTimeouts_Type()
)
ctsKeystoreRxTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystoreRxTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystoreRxTimeouts.setDescription("This object indicates the number of times the system timed out awaiting response from keystore firmware. This object is only instantiated when the value of ctsKeystoreType is 'hardwareKeystore'.")
_CtsKeystoreRxBadChecksums_Type = Counter32
_CtsKeystoreRxBadChecksums_Object = MibScalar
ctsKeystoreRxBadChecksums = _CtsKeystoreRxBadChecksums_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 9),
    _CtsKeystoreRxBadChecksums_Type()
)
ctsKeystoreRxBadChecksums.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystoreRxBadChecksums.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystoreRxBadChecksums.setDescription("This object indicates the number of message fragments the system received from keystore firmware that had bad checksum value. This object is only instantiated when the value of ctsKeystoreType is 'hardwareKeystore'.")
_CtsKeystoreRxBadFragmentLengths_Type = Counter32
_CtsKeystoreRxBadFragmentLengths_Object = MibScalar
ctsKeystoreRxBadFragmentLengths = _CtsKeystoreRxBadFragmentLengths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 10),
    _CtsKeystoreRxBadFragmentLengths_Type()
)
ctsKeystoreRxBadFragmentLengths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystoreRxBadFragmentLengths.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystoreRxBadFragmentLengths.setDescription("This object indicates the number of message fragments the system received from keystore firmware that had illegal lengths. This object is only instantiated when the value of ctsKeystoreType is 'hardwareKeystore'.")
_CtsKeystoreCorruptions_Type = Counter32
_CtsKeystoreCorruptions_Object = MibScalar
ctsKeystoreCorruptions = _CtsKeystoreCorruptions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 11),
    _CtsKeystoreCorruptions_Type()
)
ctsKeystoreCorruptions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystoreCorruptions.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystoreCorruptions.setDescription("This object indicates the number of times keystore firmware reported detection of one or more corrupted records in the hardware keystore. This object is only instantiated when the value of ctsKeystoreType is 'hardwareKeystore'.")
_CtsKeystorePasswordRecordTable_Object = MibTable
ctsKeystorePasswordRecordTable = _CtsKeystorePasswordRecordTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 13)
)
if mibBuilder.loadTexts:
    ctsKeystorePasswordRecordTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystorePasswordRecordTable.setDescription("A list of Cisco Trusted Security password records stored in the hardware or software keystore of this device.")
_CtsKeystorePasswordRecordEntry_Object = MibTableRow
ctsKeystorePasswordRecordEntry = _CtsKeystorePasswordRecordEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 13, 1)
)
ctsKeystorePasswordRecordEntry.setIndexNames(
    (1, "CISCO-TRUSTSEC-MIB", "ctsKeystorePasswordRecordName"),
)
if mibBuilder.loadTexts:
    ctsKeystorePasswordRecordEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystorePasswordRecordEntry.setDescription("An entry describing individual password record in the keystore of this device. An entry will be created or deleted from this table when a password record is added or removed from the keystore of this device.")


class _CtsKeystorePasswordRecordName_Type(SnmpAdminString):
    """Custom type ctsKeystorePasswordRecordName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtsKeystorePasswordRecordName_Type.__name__ = "SnmpAdminString"
_CtsKeystorePasswordRecordName_Object = MibTableColumn
ctsKeystorePasswordRecordName = _CtsKeystorePasswordRecordName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 13, 1, 1),
    _CtsKeystorePasswordRecordName_Type()
)
ctsKeystorePasswordRecordName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsKeystorePasswordRecordName.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystorePasswordRecordName.setDescription("This object identifies a password record.")
_CtsKeystorePasswordRecordType_Type = CtsCredentialRecordType
_CtsKeystorePasswordRecordType_Object = MibTableColumn
ctsKeystorePasswordRecordType = _CtsKeystorePasswordRecordType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 13, 1, 2),
    _CtsKeystorePasswordRecordType_Type()
)
ctsKeystorePasswordRecordType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystorePasswordRecordType.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystorePasswordRecordType.setDescription("This object indicates the type of credential in this record.")
_CtsKeystorePacRecordTable_Object = MibTable
ctsKeystorePacRecordTable = _CtsKeystorePacRecordTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 14)
)
if mibBuilder.loadTexts:
    ctsKeystorePacRecordTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystorePacRecordTable.setDescription("A list of Cisco Trusted Security PAC records stored in the hardware or software keystore of this device.")
_CtsKeystorePacRecordEntry_Object = MibTableRow
ctsKeystorePacRecordEntry = _CtsKeystorePacRecordEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 14, 1)
)
ctsKeystorePacRecordEntry.setIndexNames(
    (1, "CISCO-TRUSTSEC-MIB", "ctsKeystorePacRecordName"),
)
if mibBuilder.loadTexts:
    ctsKeystorePacRecordEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystorePacRecordEntry.setDescription("An entry describing individual PAC record in the keystore of this device. An entry will be created or deleted by the system when a PAC record is added or removed from the keystore of this device.")


class _CtsKeystorePacRecordName_Type(CtsAcsAuthorityIdentity):
    """Custom type ctsKeystorePacRecordName based on CtsAcsAuthorityIdentity"""
    subtypeSpec = CtsAcsAuthorityIdentity.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtsKeystorePacRecordName_Type.__name__ = "CtsAcsAuthorityIdentity"
_CtsKeystorePacRecordName_Object = MibTableColumn
ctsKeystorePacRecordName = _CtsKeystorePacRecordName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 14, 1, 1),
    _CtsKeystorePacRecordName_Type()
)
ctsKeystorePacRecordName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsKeystorePacRecordName.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystorePacRecordName.setDescription("The name of this PAC record.")
_CtsKeystorePacRecordType_Type = CtsCredentialRecordType
_CtsKeystorePacRecordType_Object = MibTableColumn
ctsKeystorePacRecordType = _CtsKeystorePacRecordType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 14, 1, 2),
    _CtsKeystorePacRecordType_Type()
)
ctsKeystorePacRecordType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsKeystorePacRecordType.setStatus("current")
if mibBuilder.loadTexts:
    ctsKeystorePacRecordType.setDescription("This object indicates the type of credential in this record.")
_CtsPacInfoTable_Object = MibTable
ctsPacInfoTable = _CtsPacInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 15)
)
if mibBuilder.loadTexts:
    ctsPacInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsPacInfoTable.setDescription("A list of PACs on this device.")
_CtsPacInfoEntry_Object = MibTableRow
ctsPacInfoEntry = _CtsPacInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 15, 1)
)
ctsPacInfoEntry.setIndexNames(
    (1, "CISCO-TRUSTSEC-MIB", "ctsPacAcsAuthId"),
)
if mibBuilder.loadTexts:
    ctsPacInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsPacInfoEntry.setDescription("An entry providing management information of a particular PAC record. An entry can only be created dynamically by the system when a new PAC is installed in the keystore. An entry will be deleted from this table when the PAC is removed from the keystore by the system or by the user.")


class _CtsPacAcsAuthId_Type(CtsAcsAuthorityIdentity):
    """Custom type ctsPacAcsAuthId based on CtsAcsAuthorityIdentity"""
    subtypeSpec = CtsAcsAuthorityIdentity.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtsPacAcsAuthId_Type.__name__ = "CtsAcsAuthorityIdentity"
_CtsPacAcsAuthId_Object = MibTableColumn
ctsPacAcsAuthId = _CtsPacAcsAuthId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 15, 1, 1),
    _CtsPacAcsAuthId_Type()
)
ctsPacAcsAuthId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsPacAcsAuthId.setStatus("current")
if mibBuilder.loadTexts:
    ctsPacAcsAuthId.setDescription("This object indicates the unique authority identity of the ACS server from where the PAC was downloaded.")
_CtsPacAcsDescription_Type = SnmpAdminString
_CtsPacAcsDescription_Object = MibTableColumn
ctsPacAcsDescription = _CtsPacAcsDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 15, 1, 2),
    _CtsPacAcsDescription_Type()
)
ctsPacAcsDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsPacAcsDescription.setStatus("current")
if mibBuilder.loadTexts:
    ctsPacAcsDescription.setDescription("This object indicates the description of the ACS server from where the PAC was downloaded.")


class _CtsPacType_Type(Integer32):
    """Custom type ctsPacType based on Integer32"""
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
        *(("unknown", 1),
          ("tunnel", 2),
          ("machineAuthentication", 3),
          ("userAuthorization", 4),
          ("posture", 5),
          ("ciscoTrustSec", 6))
    )


_CtsPacType_Type.__name__ = "Integer32"
_CtsPacType_Object = MibTableColumn
ctsPacType = _CtsPacType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 15, 1, 3),
    _CtsPacType_Type()
)
ctsPacType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsPacType.setStatus("current")
if mibBuilder.loadTexts:
    ctsPacType.setDescription("This object indicates the type of PAC this entry represents. 'unknown' - Any other type of PAC that is not covered below 'tunnel' - Distributed shared secret between the peer and ACS that is used to establish a secure tunnel and convey the policy of what must and can occur in the tunnel. 'machineAuthentication' - The Machine Authentication PAC contains information in the PAC opaque that identifies the machine. It is meant to be used by a machine when network access is required and no user is logged in. 'userAuthorization' - The User Authorization PAC contains information in the PAC opaque that identifies a user and provides authorization information. The User Authorization PAC is used to provide user information during stateless session resumption so user authentication MAY be skipped. 'posture' - Distributed posture checking and authorization result based on a previous posture validation. A posture PAC can be used to optimize posture validation in the case of frequent revalidations. This result is specific to the posture validation application and may be used outside the contents of EAP-FAST. 'ciscoTrustSec' - A credential dynamically provisioned in phase 0 of EAP-FAST. It is used by Trustsec to set up secure communications with the server.")
_CtsPacExpirationTime_Type = DateAndTime
_CtsPacExpirationTime_Object = MibTableColumn
ctsPacExpirationTime = _CtsPacExpirationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 15, 1, 4),
    _CtsPacExpirationTime_Type()
)
ctsPacExpirationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsPacExpirationTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsPacExpirationTime.setDescription("This object indicates the time when this PAC will be expired.")
_CtsPacTimeToRefresh_Type = Unsigned32
_CtsPacTimeToRefresh_Object = MibTableColumn
ctsPacTimeToRefresh = _CtsPacTimeToRefresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 15, 1, 5),
    _CtsPacTimeToRefresh_Type()
)
ctsPacTimeToRefresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsPacTimeToRefresh.setStatus("current")
if mibBuilder.loadTexts:
    ctsPacTimeToRefresh.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsPacTimeToRefresh.setDescription("This object indicates the time left for this PAC to be refreshed from the ACS.")
_CtsPacStatus_Type = RowStatus
_CtsPacStatus_Object = MibTableColumn
ctsPacStatus = _CtsPacStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 15, 1, 6),
    _CtsPacStatus_Type()
)
ctsPacStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsPacStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsPacStatus.setDescription("This object is used to manage the deletion of rows in this table. This object only supports the values 'active' and 'destroy'. Setting this object to 'destroy' deletes this PAC. When read, this object will always return 'active'.")
_CtsCredentialsClearAll_Type = TruthValue
_CtsCredentialsClearAll_Object = MibScalar
ctsCredentialsClearAll = _CtsCredentialsClearAll_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 3, 16),
    _CtsCredentialsClearAll_Type()
)
ctsCredentialsClearAll.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCredentialsClearAll.setStatus("current")
if mibBuilder.loadTexts:
    ctsCredentialsClearAll.setDescription("This object allows user to clear all the PACs and Cisco Trusted Security credentials on the device. Setting the object to 'true' will clear all the PACs and credentials. When read, this object will always return 'false'.")
_CtsEnvironmentDataObjects_ObjectIdentity = ObjectIdentity
ctsEnvironmentDataObjects = _CtsEnvironmentDataObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4)
)


class _CtsEnvDataLastDownloadStatus_Type(Integer32):
    """Custom type ctsEnvDataLastDownloadStatus based on Integer32"""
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
        *(("other", 1),
          ("succeeded", 2),
          ("failed", 3),
          ("inprogress", 4),
          ("incomplete", 5),
          ("timedout", 6),
          ("cleared", 7))
    )


_CtsEnvDataLastDownloadStatus_Type.__name__ = "Integer32"
_CtsEnvDataLastDownloadStatus_Object = MibScalar
ctsEnvDataLastDownloadStatus = _CtsEnvDataLastDownloadStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 1),
    _CtsEnvDataLastDownloadStatus_Type()
)
ctsEnvDataLastDownloadStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvDataLastDownloadStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvDataLastDownloadStatus.setDescription("This object indicates the status of the last attempt to download the Environment Data. 'other' - Any other state not covered by below enumerations. 'succeeded' - Environment Data download completed successfully. 'failed' - Environment Data download failed. 'inprogress'- Environment Data download is in progress. 'incomplete'- Environment Data download is incomplete. 'timedout' - Environment Data download did not start and timed out due to no response from the ACS. 'cleared' - Environment Data has been cleared by the user.")
_CtsEnvSecurityGroupTagId_Type = CtsSecurityGroupTag
_CtsEnvSecurityGroupTagId_Object = MibScalar
ctsEnvSecurityGroupTagId = _CtsEnvSecurityGroupTagId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 2),
    _CtsEnvSecurityGroupTagId_Type()
)
ctsEnvSecurityGroupTagId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupTagId.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupTagId.setDescription("This object indicates the SGT for packets originating on this device downloaded from the ACS. A value of zero for this object indicates that no SGT has been downloaded from the ACS.")
_CtsEnvSecurityGroupTagGenId_Type = CtsGenerationId
_CtsEnvSecurityGroupTagGenId_Object = MibScalar
ctsEnvSecurityGroupTagGenId = _CtsEnvSecurityGroupTagGenId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 3),
    _CtsEnvSecurityGroupTagGenId_Type()
)
ctsEnvSecurityGroupTagGenId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupTagGenId.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupTagGenId.setDescription("This object indicates the generation identifier associated with the downloaded SGT on this device.")
_CtsEnvDataLastUpdate_Type = DateAndTime
_CtsEnvDataLastUpdate_Object = MibScalar
ctsEnvDataLastUpdate = _CtsEnvDataLastUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 4),
    _CtsEnvDataLastUpdate_Type()
)
ctsEnvDataLastUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvDataLastUpdate.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvDataLastUpdate.setDescription("This object indicates the last time Cisco Trusted Security Environment Data was successfully updated from ACS. This object will contain 0-1-1,00:00:00:0 if Environment Data has never been successfully updated from ACS.")
_CtsEnvDataRefreshInterval_Type = Unsigned32
_CtsEnvDataRefreshInterval_Object = MibScalar
ctsEnvDataRefreshInterval = _CtsEnvDataRefreshInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 5),
    _CtsEnvDataRefreshInterval_Type()
)
ctsEnvDataRefreshInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvDataRefreshInterval.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvDataRefreshInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsEnvDataRefreshInterval.setDescription("This object indicates the time interval for which Trusted Security Environment Data is valid. The Trusted Security Environment Data will be refreshed i.e. downloaded from the ACS after this time period has elapsed.")
_CtsEnvDataTimeLeft_Type = Unsigned32
_CtsEnvDataTimeLeft_Object = MibScalar
ctsEnvDataTimeLeft = _CtsEnvDataTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 6),
    _CtsEnvDataTimeLeft_Type()
)
ctsEnvDataTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvDataTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvDataTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsEnvDataTimeLeft.setDescription("This object indicates the time left for the currently installed Trusted Security Environment Data to expire.")
_CtsEnvDataTimeToRefresh_Type = Unsigned32
_CtsEnvDataTimeToRefresh_Object = MibScalar
ctsEnvDataTimeToRefresh = _CtsEnvDataTimeToRefresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 7),
    _CtsEnvDataTimeToRefresh_Type()
)
ctsEnvDataTimeToRefresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvDataTimeToRefresh.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvDataTimeToRefresh.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsEnvDataTimeToRefresh.setDescription("This object indicates the time interval after which Trusted Security Environment Data will be refreshed i.e. downloaded from the ACS due to Environment Data expiration or refresh failure.")


class _CtsEnvDataSource_Type(Integer32):
    """Custom type ctsEnvDataSource based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("cached", 2),
          ("downloaded", 3))
    )


_CtsEnvDataSource_Type.__name__ = "Integer32"
_CtsEnvDataSource_Object = MibScalar
ctsEnvDataSource = _CtsEnvDataSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 8),
    _CtsEnvDataSource_Type()
)
ctsEnvDataSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvDataSource.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvDataSource.setDescription("This object indicates the source of current Environment Data installed on the system. 'none' - No Environment Data is currently installed. 'cached' - Environment Data is installed from non-volatile storage on the system. 'downloaded' - Environment Data is downloaded from the ACS.")


class _CtsEnvDataAction_Type(Integer32):
    """Custom type ctsEnvDataAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("refresh", 2))
    )


_CtsEnvDataAction_Type.__name__ = "Integer32"
_CtsEnvDataAction_Object = MibScalar
ctsEnvDataAction = _CtsEnvDataAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 9),
    _CtsEnvDataAction_Type()
)
ctsEnvDataAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsEnvDataAction.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvDataAction.setDescription("This object allows user to specify the action to be taken for all the Cisco Trusted Security Environment Data on this device. When read, this object always returns the value 'none'. 'none' - No operation. 'refresh' - Refresh all the Trusted Security Environment Data on the device.")
_CtsEnvSecurityGroupNameTable_Object = MibTable
ctsEnvSecurityGroupNameTable = _CtsEnvSecurityGroupNameTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 16)
)
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameTable.setDescription("A list of Security Group Names in Cisco Trusted Security environment.")
_CtsEnvSecurityGroupNameEntry_Object = MibTableRow
ctsEnvSecurityGroupNameEntry = _CtsEnvSecurityGroupNameEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 16, 1)
)
ctsEnvSecurityGroupNameEntry.setIndexNames(
    (0, "CISCO-TRUSTSEC-MIB", "ctsEnvSecurityGroupNameSgt"),
)
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameEntry.setDescription("An entry listing the name assigned to each SGT in Cisco Trusted Security environment. Entries will be populated in this table when system downloads Security Group Name information as part of Trusted Security Environment Data.")


class _CtsEnvSecurityGroupNameSgt_Type(CtsSecurityGroupTag):
    """Custom type ctsEnvSecurityGroupNameSgt based on CtsSecurityGroupTag"""
    subtypeSpec = CtsSecurityGroupTag.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CtsEnvSecurityGroupNameSgt_Type.__name__ = "CtsSecurityGroupTag"
_CtsEnvSecurityGroupNameSgt_Object = MibTableColumn
ctsEnvSecurityGroupNameSgt = _CtsEnvSecurityGroupNameSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 16, 1, 1),
    _CtsEnvSecurityGroupNameSgt_Type()
)
ctsEnvSecurityGroupNameSgt.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameSgt.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameSgt.setDescription("This object identifies a SGT in Trusted Security environment.")
_CtsEnvSecurityGroupNameSgtGenId_Type = CtsGenerationId
_CtsEnvSecurityGroupNameSgtGenId_Object = MibTableColumn
ctsEnvSecurityGroupNameSgtGenId = _CtsEnvSecurityGroupNameSgtGenId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 16, 1, 2),
    _CtsEnvSecurityGroupNameSgtGenId_Type()
)
ctsEnvSecurityGroupNameSgtGenId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameSgtGenId.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameSgtGenId.setDescription("This object indicates the Generation Identifier associated with this SGT.")


class _CtsEnvSecurityGroupNameSgtFlag_Type(Bits):
    """Custom type ctsEnvSecurityGroupNameSgtFlag based on Bits"""
    namedValues = NamedValues(
        *(("recognizedSgt", 0),
          ("unicastSgt", 1))
    )

_CtsEnvSecurityGroupNameSgtFlag_Type.__name__ = "Bits"
_CtsEnvSecurityGroupNameSgtFlag_Object = MibTableColumn
ctsEnvSecurityGroupNameSgtFlag = _CtsEnvSecurityGroupNameSgtFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 16, 1, 3),
    _CtsEnvSecurityGroupNameSgtFlag_Type()
)
ctsEnvSecurityGroupNameSgtFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameSgtFlag.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupNameSgtFlag.setDescription("This object indicates the flag associated with this SGT. 'recognizedSgt' - indicates a recognized SGT when set to 1, else indicates a reserved SGT. 'unicastSgt' - indicates a unicast SGT when set to 1, else indicates a multicast SGT.")
_CtsEnvSecurityGroupName_Type = SnmpAdminString
_CtsEnvSecurityGroupName_Object = MibTableColumn
ctsEnvSecurityGroupName = _CtsEnvSecurityGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 4, 16, 1, 4),
    _CtsEnvSecurityGroupName_Type()
)
ctsEnvSecurityGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupName.setStatus("current")
if mibBuilder.loadTexts:
    ctsEnvSecurityGroupName.setDescription("This object indicates the Security Group Name assigned to this SGT.")
_CtsNotifsControlObjects_ObjectIdentity = ObjectIdentity
ctsNotifsControlObjects = _CtsNotifsControlObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 5)
)
_CtsSwKeystoreFileErrNotifEnable_Type = TruthValue
_CtsSwKeystoreFileErrNotifEnable_Object = MibScalar
ctsSwKeystoreFileErrNotifEnable = _CtsSwKeystoreFileErrNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 5, 1),
    _CtsSwKeystoreFileErrNotifEnable_Type()
)
ctsSwKeystoreFileErrNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsSwKeystoreFileErrNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsSwKeystoreFileErrNotifEnable.setDescription("This object specifies if the system generates ctsSwKeystoreFileErrNotif. A value of 'false' will prevent ctsSwKeystoreFileErrNotif notifications from being generated by this system.")
_CtsSwKeystoreSyncFailNotifEnable_Type = TruthValue
_CtsSwKeystoreSyncFailNotifEnable_Object = MibScalar
ctsSwKeystoreSyncFailNotifEnable = _CtsSwKeystoreSyncFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 5, 2),
    _CtsSwKeystoreSyncFailNotifEnable_Type()
)
ctsSwKeystoreSyncFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsSwKeystoreSyncFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsSwKeystoreSyncFailNotifEnable.setDescription("This object specifies if the system generates ctsSwKeystoreSyncFailNotif. A value of 'false' will prevent ctsSwKeystoreSyncFailNotif notifications from being generated by this system.")
_CtsAuthzCacheFileErrNotifEnable_Type = TruthValue
_CtsAuthzCacheFileErrNotifEnable_Object = MibScalar
ctsAuthzCacheFileErrNotifEnable = _CtsAuthzCacheFileErrNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 5, 3),
    _CtsAuthzCacheFileErrNotifEnable_Type()
)
ctsAuthzCacheFileErrNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsAuthzCacheFileErrNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsAuthzCacheFileErrNotifEnable.setDescription("This object specifies if the system generates ctsAuthzCacheFileErrNotif. A value of 'false' will prevent ctsAuthzCacheFileErrNotif notifications from being generated by this system.")
_CtsCacheFileAccessErrNotifEnable_Type = TruthValue
_CtsCacheFileAccessErrNotifEnable_Object = MibScalar
ctsCacheFileAccessErrNotifEnable = _CtsCacheFileAccessErrNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 5, 4),
    _CtsCacheFileAccessErrNotifEnable_Type()
)
ctsCacheFileAccessErrNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCacheFileAccessErrNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsCacheFileAccessErrNotifEnable.setDescription("This object specifies if the system generates ctsCacheFileAccessErrNotif. A value of 'false' will prevent ctsCacheFileAccessErrNotif notifications from being generated by this system.")
_CtsSrcEntropyFailNotifEnable_Type = TruthValue
_CtsSrcEntropyFailNotifEnable_Object = MibScalar
ctsSrcEntropyFailNotifEnable = _CtsSrcEntropyFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 5, 5),
    _CtsSrcEntropyFailNotifEnable_Type()
)
ctsSrcEntropyFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsSrcEntropyFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsSrcEntropyFailNotifEnable.setDescription("This object specifies if the system generates ctsSrcEntropyFailNotif. A value of 'false' will prevent ctsSrcEntropyFailNotif notifications from being generated by this system.")
_CtsSapRandomNumberFailNotifEnable_Type = TruthValue
_CtsSapRandomNumberFailNotifEnable_Object = MibScalar
ctsSapRandomNumberFailNotifEnable = _CtsSapRandomNumberFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 5, 6),
    _CtsSapRandomNumberFailNotifEnable_Type()
)
ctsSapRandomNumberFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsSapRandomNumberFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsSapRandomNumberFailNotifEnable.setDescription("This object specifies if the system generates ctsSapRandomNumberFailNotif. A value of 'false' will prevent ctsSapRandomNumberFailNotif notifications from being generated by this system.")
_CtsNotifsInfoObjects_ObjectIdentity = ObjectIdentity
ctsNotifsInfoObjects = _CtsNotifsInfoObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 6)
)


class _CtsFileErrNotifReason_Type(Integer32):
    """Custom type ctsFileErrNotifReason based on Integer32"""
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
        *(("openFailedForWrite", 1),
          ("writeFailed", 2),
          ("openFailedForRead", 3),
          ("readFailed", 4),
          ("badMagic", 5),
          ("unexpectedEof", 6),
          ("badHeader", 7))
    )


_CtsFileErrNotifReason_Type.__name__ = "Integer32"
_CtsFileErrNotifReason_Object = MibScalar
ctsFileErrNotifReason = _CtsFileErrNotifReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 6, 1),
    _CtsFileErrNotifReason_Type()
)
ctsFileErrNotifReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsFileErrNotifReason.setStatus("current")
if mibBuilder.loadTexts:
    ctsFileErrNotifReason.setDescription("This object indicates the reason file error related notification was generated. 'openFailedForWrite' - System failed to open a file to write TrustSec information. 'writeFailed' - System failed to write TrustSec information to a file. 'openFailedForRead' - System failed to open a file to read TrustSec information. 'readFailed' - System failed to read TrustSec information from a file. 'badMagic' - A bad magic number was encountered for a TrustSec file. 'unexpectedEof' - A record of unexpected length is found in TrustSec file. 'badHeader' - Bad file header was encountered for a TrustSec file.")


class _CtsSwKeystoreSyncFailNotifReason_Type(Integer32):
    """Custom type ctsSwKeystoreSyncFailNotifReason based on Integer32"""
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
        *(("ipcPortCreationFailed", 1),
          ("ipcPortOpenFailed", 2),
          ("ipcConnectionFailure", 3),
          ("ipcSendFailure", 4),
          ("standbyIncompatible", 5),
          ("syncProcessCreationFailed", 6))
    )


_CtsSwKeystoreSyncFailNotifReason_Type.__name__ = "Integer32"
_CtsSwKeystoreSyncFailNotifReason_Object = MibScalar
ctsSwKeystoreSyncFailNotifReason = _CtsSwKeystoreSyncFailNotifReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 6, 2),
    _CtsSwKeystoreSyncFailNotifReason_Type()
)
ctsSwKeystoreSyncFailNotifReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsSwKeystoreSyncFailNotifReason.setStatus("current")
if mibBuilder.loadTexts:
    ctsSwKeystoreSyncFailNotifReason.setDescription("This object indicates the reason ctsSwKeystoreSyncFailNotif notification was generated. 'ipcPortCreationFailed' - Keystore information could not be synced because the system failed to create port for Inter-Process communication between the active and the standby supervisors. 'ipcPortOpenFailed' - Keystore information could not be synced because the system failed to open port for Inter-Process communication between the active and the standby supervisors. 'ipcConnectionFailure' - Keystore information could not be synced because Inter-Process communication connection failed between the active and the standby supervisors. 'ipcSendFailure' - Keystore information could not be synced because Inter-Process Communication messages could not be sent to the standby supervisor. 'standbyIncompatible' - Keystore information could not be synced because the standby supervisor is not compatible with the active supervisor. 'syncProcessCreationFailed' - Keystore information could not be synced because the system failed to create the sync process.")
_CtsNotifMessageString_Type = SnmpAdminString
_CtsNotifMessageString_Object = MibScalar
ctsNotifMessageString = _CtsNotifMessageString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 6, 3),
    _CtsNotifMessageString_Type()
)
ctsNotifMessageString.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsNotifMessageString.setStatus("current")
if mibBuilder.loadTexts:
    ctsNotifMessageString.setDescription("The object indicates additional information for a TrustSec notification.")
_CtsCriticalAuthObjects_ObjectIdentity = ObjectIdentity
ctsCriticalAuthObjects = _CtsCriticalAuthObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 7)
)
_CtsCriticalAuthEnabled_Type = TruthValue
_CtsCriticalAuthEnabled_Object = MibScalar
ctsCriticalAuthEnabled = _CtsCriticalAuthEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 7, 1),
    _CtsCriticalAuthEnabled_Type()
)
ctsCriticalAuthEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCriticalAuthEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsCriticalAuthEnabled.setDescription("This object specifies if the Critical-Auth functionality is enabled in the system. Setting the object to 'true' will enable Critical-Auth functionality in the system and 'false' will disable the Critical-Auth functionality. Before enable ctsCriticalAuthEnable ctsCriticalAuthPeerSgt need to be configured.")


class _CtsCriticalAuthFallback_Type(Integer32):
    """Custom type ctsCriticalAuthFallback based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("default", 1),
          ("cache", 2))
    )


_CtsCriticalAuthFallback_Type.__name__ = "Integer32"
_CtsCriticalAuthFallback_Object = MibScalar
ctsCriticalAuthFallback = _CtsCriticalAuthFallback_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 7, 2),
    _CtsCriticalAuthFallback_Type()
)
ctsCriticalAuthFallback.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCriticalAuthFallback.setStatus("current")
if mibBuilder.loadTexts:
    ctsCriticalAuthFallback.setDescription("This object specifies the CTS Critical-Auth fallback policy. default - Critical-Auth fallback policy is default. cache - Critical-Auth fallback policy is cache.")
_CtsCriticalAuthPeerSgt_Type = CtsSecurityGroupTag
_CtsCriticalAuthPeerSgt_Object = MibScalar
ctsCriticalAuthPeerSgt = _CtsCriticalAuthPeerSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 7, 3),
    _CtsCriticalAuthPeerSgt_Type()
)
ctsCriticalAuthPeerSgt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCriticalAuthPeerSgt.setStatus("current")
if mibBuilder.loadTexts:
    ctsCriticalAuthPeerSgt.setDescription("This object specifies the CTS Critical-Auth SGT tag of the remote peer. ctsCriticalAuthPeerSgt cannot be set to zero when ctsCriticalAuthEnable is enable. ctsCriticalAuthPeerSgtTrust will be set to untrusted by default during set operation of ctsCriticalAuthPeerSgt. User need to explicitly override the ctsCriticalAuthPeerSgtTrust to trusted if required.")
_CtsCriticalAuthPeerSgtTrust_Type = TruthValue
_CtsCriticalAuthPeerSgtTrust_Object = MibScalar
ctsCriticalAuthPeerSgtTrust = _CtsCriticalAuthPeerSgtTrust_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 7, 4),
    _CtsCriticalAuthPeerSgtTrust_Type()
)
ctsCriticalAuthPeerSgtTrust.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCriticalAuthPeerSgtTrust.setStatus("current")
if mibBuilder.loadTexts:
    ctsCriticalAuthPeerSgtTrust.setDescription("This object specifies the CTS Critical-Auth peer's sgt trust state. This object can only be set when ctsCriticalAuthPeerSgt is non-zero.")


class _CtsCriticalAuthDefaultPmk_Type(OctetString):
    """Custom type ctsCriticalAuthDefaultPmk based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(32, 32),
    )


_CtsCriticalAuthDefaultPmk_Type.__name__ = "OctetString"
_CtsCriticalAuthDefaultPmk_Object = MibScalar
ctsCriticalAuthDefaultPmk = _CtsCriticalAuthDefaultPmk_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 7, 5),
    _CtsCriticalAuthDefaultPmk_Type()
)
ctsCriticalAuthDefaultPmk.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsCriticalAuthDefaultPmk.setStatus("current")
if mibBuilder.loadTexts:
    ctsCriticalAuthDefaultPmk.setDescription("This object specifies the CTS Critical-Auth default PMK used by SAP. The purpose of this object is to only allow configuration of Critical-Auth PMK. The ctsCriticalAuthViewDefaultPmk object is used to display the default Critical-Auth PMK.")


class _CtsCriticalAuthViewDefaultPmk_Type(OctetString):
    """Custom type ctsCriticalAuthViewDefaultPmk based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CtsCriticalAuthViewDefaultPmk_Type.__name__ = "OctetString"
_CtsCriticalAuthViewDefaultPmk_Object = MibScalar
ctsCriticalAuthViewDefaultPmk = _CtsCriticalAuthViewDefaultPmk_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 1, 7, 6),
    _CtsCriticalAuthViewDefaultPmk_Type()
)
ctsCriticalAuthViewDefaultPmk.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsCriticalAuthViewDefaultPmk.setStatus("current")
if mibBuilder.loadTexts:
    ctsCriticalAuthViewDefaultPmk.setDescription("This object indicates the CTS Critical-Auth default PMK. The purpose of this object is to only display the configured Critical-Auth PMK. A zero length string for this objects indicates the SAP negotiation is disabled. The ctsCriticalAuthDefaultPmk object is used to configure the PMK.")
_CiscoTrustSecMIBConform_ObjectIdentity = ObjectIdentity
ciscoTrustSecMIBConform = _CiscoTrustSecMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2)
)
_CiscoTrustSecMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTrustSecMIBCompliances = _CiscoTrustSecMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 1)
)
_CiscoTrustSecMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTrustSecMIBGroups = _CiscoTrustSecMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2)
)

# Managed Objects groups

ciscoTrustSecCacheGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 1)
)
ciscoTrustSecCacheGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsCacheEnabled"),
        ("CISCO-TRUSTSEC-MIB", "ctsCacheNvStorage"),
        ("CISCO-TRUSTSEC-MIB", "ctsCacheClear"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecCacheGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecCacheGroup.setDescription("A collection of objects that provides the cache configuration for TrustSec in the system.")

ciscoTrustSecSgtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 2)
)
ciscoTrustSecSgtGroup.setObjects(
    ("CISCO-TRUSTSEC-MIB", "ctsSecurityGroupTagId")
)
if mibBuilder.loadTexts:
    ciscoTrustSecSgtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecSgtGroup.setDescription("A collection of objects to manage SGT for TrustSec.")

ciscoTrustSecCredentialsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 3)
)
ciscoTrustSecCredentialsGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsDeviceId"),
        ("CISCO-TRUSTSEC-MIB", "ctsDevicePasswordType"),
        ("CISCO-TRUSTSEC-MIB", "ctsDevicePassword"),
        ("CISCO-TRUSTSEC-MIB", "ctsKeystoreType"),
        ("CISCO-TRUSTSEC-MIB", "ctsKeystorePasswordRecordType"),
        ("CISCO-TRUSTSEC-MIB", "ctsKeystorePacRecordType"),
        ("CISCO-TRUSTSEC-MIB", "ctsPacAcsDescription"),
        ("CISCO-TRUSTSEC-MIB", "ctsPacType"),
        ("CISCO-TRUSTSEC-MIB", "ctsPacExpirationTime"),
        ("CISCO-TRUSTSEC-MIB", "ctsPacTimeToRefresh"),
        ("CISCO-TRUSTSEC-MIB", "ctsPacStatus"),
        ("CISCO-TRUSTSEC-MIB", "ctsCredentialsClearAll"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecCredentialsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecCredentialsGroup.setDescription("A collection of objects to manage credentials parameters for TrustSec.")

ciscoTrustSecHwKeystoreInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 4)
)
ciscoTrustSecHwKeystoreInfoGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsKeystoreFwVersion"),
        ("CISCO-TRUSTSEC-MIB", "ctsKeystoreFwAlerts"),
        ("CISCO-TRUSTSEC-MIB", "ctsKeystoreFwResets"),
        ("CISCO-TRUSTSEC-MIB", "ctsKeystoreRxTimeouts"),
        ("CISCO-TRUSTSEC-MIB", "ctsKeystoreRxBadChecksums"),
        ("CISCO-TRUSTSEC-MIB", "ctsKeystoreRxBadFragmentLengths"),
        ("CISCO-TRUSTSEC-MIB", "ctsKeystoreCorruptions"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecHwKeystoreInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecHwKeystoreInfoGroup.setDescription("A collection of objects to manage hardware keystore for TrustSec.")

ciscoTrustSecEnvDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 5)
)
ciscoTrustSecEnvDataGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsEnvDataLastDownloadStatus"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvSecurityGroupTagId"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvSecurityGroupTagGenId"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvDataLastUpdate"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvDataRefreshInterval"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvDataTimeLeft"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvDataTimeToRefresh"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvDataSource"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvDataAction"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecEnvDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecEnvDataGroup.setDescription("A collection of objects to manage Environment Data for TrustSec.")

ciscoTrustSecSgtAssignmentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 6)
)
ciscoTrustSecSgtAssignmentGroup.setObjects(
    ("CISCO-TRUSTSEC-MIB", "ctsSgtAssignmentMethod")
)
if mibBuilder.loadTexts:
    ciscoTrustSecSgtAssignmentGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecSgtAssignmentGroup.setDescription("A collection of objects to manage assignment of TrustSec SGT.")

ciscoTrustSecEnvSecGroupNameGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 7)
)
ciscoTrustSecEnvSecGroupNameGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsEnvSecurityGroupNameSgtGenId"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvSecurityGroupNameSgtFlag"),
        ("CISCO-TRUSTSEC-MIB", "ctsEnvSecurityGroupName"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecEnvSecGroupNameGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecEnvSecGroupNameGroup.setDescription("A collection of object(s) to manage Security Group Name information for TrustSec.")

ciscoTrustSecSwKeystoreNotifsInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 8)
)
ciscoTrustSecSwKeystoreNotifsInfoGroup.setObjects(
    ("CISCO-TRUSTSEC-MIB", "ctsSwKeystoreSyncFailNotifReason")
)
if mibBuilder.loadTexts:
    ciscoTrustSecSwKeystoreNotifsInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecSwKeystoreNotifsInfoGroup.setDescription("A collection of object(s) to provide information regarding software keystore notifications for TrustSec.")

ciscoTrustSecSwKeystoreNotifsControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 9)
)
ciscoTrustSecSwKeystoreNotifsControlGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsSwKeystoreFileErrNotifEnable"),
        ("CISCO-TRUSTSEC-MIB", "ctsSwKeystoreSyncFailNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecSwKeystoreNotifsControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecSwKeystoreNotifsControlGroup.setDescription("A collection of object(s) to control software keystore notifications for TrustSec.")

ciscoTrustSecFileErrNotifsInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 11)
)
ciscoTrustSecFileErrNotifsInfoGroup.setObjects(
    ("CISCO-TRUSTSEC-MIB", "ctsFileErrNotifReason")
)
if mibBuilder.loadTexts:
    ciscoTrustSecFileErrNotifsInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecFileErrNotifsInfoGroup.setDescription("A collection of object(s) to provide information regarding file error related notifications for TrustSec.")

ciscoTrustSecNotifsMessageStringInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 12)
)
ciscoTrustSecNotifsMessageStringInfoGroup.setObjects(
    ("CISCO-TRUSTSEC-MIB", "ctsNotifMessageString")
)
if mibBuilder.loadTexts:
    ciscoTrustSecNotifsMessageStringInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecNotifsMessageStringInfoGroup.setDescription("A collection of object(s) to provide information regarding TrustSec notification.")

ciscoTrustSecCacheFileNotifsControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 13)
)
ciscoTrustSecCacheFileNotifsControlGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsAuthzCacheFileErrNotifEnable"),
        ("CISCO-TRUSTSEC-MIB", "ctsCacheFileAccessErrNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecCacheFileNotifsControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecCacheFileNotifsControlGroup.setDescription("A collection of object(s) to control cache file related notifications for TrustSec.")

ciscoTrustSecCtrDrbgNotifsControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 15)
)
ciscoTrustSecCtrDrbgNotifsControlGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsSrcEntropyFailNotifEnable"),
        ("CISCO-TRUSTSEC-MIB", "ctsSapRandomNumberFailNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecCtrDrbgNotifsControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecCtrDrbgNotifsControlGroup.setDescription("A collection of object(s) to control CTR-DRBG related notifications for TrustSec.")

ciscoTrustSecCrtclAuthGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 17)
)
ciscoTrustSecCrtclAuthGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsCriticalAuthEnabled"),
        ("CISCO-TRUSTSEC-MIB", "ctsCriticalAuthFallback"),
        ("CISCO-TRUSTSEC-MIB", "ctsCriticalAuthPeerSgt"),
        ("CISCO-TRUSTSEC-MIB", "ctsCriticalAuthPeerSgtTrust"),
        ("CISCO-TRUSTSEC-MIB", "ctsCriticalAuthDefaultPmk"),
        ("CISCO-TRUSTSEC-MIB", "ctsCriticalAuthViewDefaultPmk"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecCrtclAuthGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecCrtclAuthGroup.setDescription("A collection of CTS Critical Auth Config objects")


# Notification objects

ctsSwKeystoreFileErrNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 0, 1)
)
ctsSwKeystoreFileErrNotif.setObjects(
    ("CISCO-TRUSTSEC-MIB", "ctsFileErrNotifReason")
)
if mibBuilder.loadTexts:
    ctsSwKeystoreFileErrNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsSwKeystoreFileErrNotif.setDescription("A ctsSwKeystoreFileErrNotif is generated when system encounters an error while performing operation on the software keystore file.")

ctsSwKeystoreSyncFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 0, 2)
)
ctsSwKeystoreSyncFailNotif.setObjects(
    ("CISCO-TRUSTSEC-MIB", "ctsSwKeystoreSyncFailNotifReason")
)
if mibBuilder.loadTexts:
    ctsSwKeystoreSyncFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsSwKeystoreSyncFailNotif.setDescription("A ctsSwKeystoreSyncFailNotifReason is generated when system fails to sync software keystore information from the active supervisor to the standby supervisor.")

ctsAuthzCacheFileErrNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 0, 3)
)
ctsAuthzCacheFileErrNotif.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsFileErrNotifReason"),
        ("CISCO-TRUSTSEC-MIB", "ctsNotifMessageString"))
)
if mibBuilder.loadTexts:
    ctsAuthzCacheFileErrNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsAuthzCacheFileErrNotif.setDescription("A ctsAuthzCacheFileErrNotif is generated when the system encounters error downloading TrustSec authorization related environment data to a cache file.")

ctsCacheFileAccessErrNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 0, 4)
)
ctsCacheFileAccessErrNotif.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsFileErrNotifReason"),
        ("CISCO-TRUSTSEC-MIB", "ctsNotifMessageString"))
)
if mibBuilder.loadTexts:
    ctsCacheFileAccessErrNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsCacheFileAccessErrNotif.setDescription("A ctsCacheFileAccessErrNotif is generated when the system fails to perform open/read/write operation for a TrustSec cache file.")

ctsSrcEntropyFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 0, 5)
)
if mibBuilder.loadTexts:
    ctsSrcEntropyFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsSrcEntropyFailNotif.setDescription("A ctsSrcEntropyFailNotif is generated when the periodic health tests for the CTR-DRBG (Counter- Deterministic Random Bit Generator) implementation fails due to issues with the source entropy.")

ctsSapRandomNumberFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 0, 6)
)
ctsSapRandomNumberFailNotif.setObjects(
    ("CISCO-TRUSTSEC-MIB", "ctsNotifMessageString")
)
if mibBuilder.loadTexts:
    ctsSapRandomNumberFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsSapRandomNumberFailNotif.setDescription("A ctsSapRandomNumberFailNotif is generated when the the system fails to obtain a random number from CTR-DRBG block for SAP (Security Association Protocol) key-counter.")


# Notifications groups

ciscoTrustSecSwKeystoreNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 10)
)
ciscoTrustSecSwKeystoreNotifsGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsSwKeystoreFileErrNotif"),
        ("CISCO-TRUSTSEC-MIB", "ctsSwKeystoreSyncFailNotif"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecSwKeystoreNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSwKeystoreNotifsGroup.setDescription("A collection of software keystore related notifications for TrustSec.")

ciscoTrustSecCacheFileNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 14)
)
ciscoTrustSecCacheFileNotifsGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsAuthzCacheFileErrNotif"),
        ("CISCO-TRUSTSEC-MIB", "ctsCacheFileAccessErrNotif"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecCacheFileNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecCacheFileNotifsGroup.setDescription("A collection of TrustSec cache file related notifications.")

ciscoTrustSecCtrDrbgNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 2, 16)
)
ciscoTrustSecCtrDrbgNotifsGroup.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ctsSrcEntropyFailNotif"),
        ("CISCO-TRUSTSEC-MIB", "ctsSapRandomNumberFailNotif"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecCtrDrbgNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecCtrDrbgNotifsGroup.setDescription("A collection of CTR-DRBG related notifications for TrustSec.")


# Agent capabilities


# Module compliance

ciscoTrustSecMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 1, 1)
)
ciscoTrustSecMIBCompliance.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCacheGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSgtGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCredentialsGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecHwKeystoreInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecEnvDataGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSgtAssignmentGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecMIBCompliance.setDescription("The compliance statement for the CISCO-TRUSTSEC-MIB.")

ciscoTrustSecMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 1, 2)
)
ciscoTrustSecMIBCompliance2.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCacheGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSgtGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCredentialsGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecHwKeystoreInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecEnvDataGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSgtAssignmentGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecEnvSecGroupNameGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecMIBCompliance2.setDescription("The compliance statement for the CISCO-TRUSTSEC-MIB.")

ciscoTrustSecMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 1, 3)
)
ciscoTrustSecMIBCompliance3.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCacheGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSgtGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCredentialsGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecHwKeystoreInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecEnvDataGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSgtAssignmentGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecEnvSecGroupNameGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSwKeystoreNotifsInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSwKeystoreNotifsControlGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSwKeystoreNotifsGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecFileErrNotifsInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecNotifsMessageStringInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCacheFileNotifsControlGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCacheFileNotifsGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCtrDrbgNotifsControlGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCtrDrbgNotifsGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecMIBCompliance3.setDescription("The compliance statement for the CISCO-TRUSTSEC-MIB.")

ciscoTrustSecMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 730, 2, 1, 4)
)
ciscoTrustSecMIBCompliance4.setObjects(
      *(("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCacheGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSgtGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCredentialsGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecHwKeystoreInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecEnvDataGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSgtAssignmentGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecEnvSecGroupNameGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSwKeystoreNotifsInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSwKeystoreNotifsControlGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecSwKeystoreNotifsGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecFileErrNotifsInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecNotifsMessageStringInfoGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCacheFileNotifsControlGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCacheFileNotifsGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCtrDrbgNotifsControlGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCtrDrbgNotifsGroup"),
        ("CISCO-TRUSTSEC-MIB", "ciscoTrustSecCrtclAuthGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBCompliance4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecMIBCompliance4.setDescription("The compliance statement for the CISCO-TRUSTSEC-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TRUSTSEC-MIB",
    **{"ciscoTrustSecMIB": ciscoTrustSecMIB,
       "ciscoTrustSecMIBNotifs": ciscoTrustSecMIBNotifs,
       "ctsSwKeystoreFileErrNotif": ctsSwKeystoreFileErrNotif,
       "ctsSwKeystoreSyncFailNotif": ctsSwKeystoreSyncFailNotif,
       "ctsAuthzCacheFileErrNotif": ctsAuthzCacheFileErrNotif,
       "ctsCacheFileAccessErrNotif": ctsCacheFileAccessErrNotif,
       "ctsSrcEntropyFailNotif": ctsSrcEntropyFailNotif,
       "ctsSapRandomNumberFailNotif": ctsSapRandomNumberFailNotif,
       "ciscoTrustSecMIBObjects": ciscoTrustSecMIBObjects,
       "ctsCacheObjects": ctsCacheObjects,
       "ctsCacheEnabled": ctsCacheEnabled,
       "ctsCacheNvStorage": ctsCacheNvStorage,
       "ctsCacheClear": ctsCacheClear,
       "ctsSgtObjects": ctsSgtObjects,
       "ctsSecurityGroupTagId": ctsSecurityGroupTagId,
       "ctsSgtAssignmentMethod": ctsSgtAssignmentMethod,
       "ctsCredentialObjects": ctsCredentialObjects,
       "ctsDeviceId": ctsDeviceId,
       "ctsDevicePasswordType": ctsDevicePasswordType,
       "ctsDevicePassword": ctsDevicePassword,
       "ctsKeystoreType": ctsKeystoreType,
       "ctsKeystoreFwVersion": ctsKeystoreFwVersion,
       "ctsKeystoreFwAlerts": ctsKeystoreFwAlerts,
       "ctsKeystoreFwResets": ctsKeystoreFwResets,
       "ctsKeystoreRxTimeouts": ctsKeystoreRxTimeouts,
       "ctsKeystoreRxBadChecksums": ctsKeystoreRxBadChecksums,
       "ctsKeystoreRxBadFragmentLengths": ctsKeystoreRxBadFragmentLengths,
       "ctsKeystoreCorruptions": ctsKeystoreCorruptions,
       "ctsKeystorePasswordRecordTable": ctsKeystorePasswordRecordTable,
       "ctsKeystorePasswordRecordEntry": ctsKeystorePasswordRecordEntry,
       "ctsKeystorePasswordRecordName": ctsKeystorePasswordRecordName,
       "ctsKeystorePasswordRecordType": ctsKeystorePasswordRecordType,
       "ctsKeystorePacRecordTable": ctsKeystorePacRecordTable,
       "ctsKeystorePacRecordEntry": ctsKeystorePacRecordEntry,
       "ctsKeystorePacRecordName": ctsKeystorePacRecordName,
       "ctsKeystorePacRecordType": ctsKeystorePacRecordType,
       "ctsPacInfoTable": ctsPacInfoTable,
       "ctsPacInfoEntry": ctsPacInfoEntry,
       "ctsPacAcsAuthId": ctsPacAcsAuthId,
       "ctsPacAcsDescription": ctsPacAcsDescription,
       "ctsPacType": ctsPacType,
       "ctsPacExpirationTime": ctsPacExpirationTime,
       "ctsPacTimeToRefresh": ctsPacTimeToRefresh,
       "ctsPacStatus": ctsPacStatus,
       "ctsCredentialsClearAll": ctsCredentialsClearAll,
       "ctsEnvironmentDataObjects": ctsEnvironmentDataObjects,
       "ctsEnvDataLastDownloadStatus": ctsEnvDataLastDownloadStatus,
       "ctsEnvSecurityGroupTagId": ctsEnvSecurityGroupTagId,
       "ctsEnvSecurityGroupTagGenId": ctsEnvSecurityGroupTagGenId,
       "ctsEnvDataLastUpdate": ctsEnvDataLastUpdate,
       "ctsEnvDataRefreshInterval": ctsEnvDataRefreshInterval,
       "ctsEnvDataTimeLeft": ctsEnvDataTimeLeft,
       "ctsEnvDataTimeToRefresh": ctsEnvDataTimeToRefresh,
       "ctsEnvDataSource": ctsEnvDataSource,
       "ctsEnvDataAction": ctsEnvDataAction,
       "ctsEnvSecurityGroupNameTable": ctsEnvSecurityGroupNameTable,
       "ctsEnvSecurityGroupNameEntry": ctsEnvSecurityGroupNameEntry,
       "ctsEnvSecurityGroupNameSgt": ctsEnvSecurityGroupNameSgt,
       "ctsEnvSecurityGroupNameSgtGenId": ctsEnvSecurityGroupNameSgtGenId,
       "ctsEnvSecurityGroupNameSgtFlag": ctsEnvSecurityGroupNameSgtFlag,
       "ctsEnvSecurityGroupName": ctsEnvSecurityGroupName,
       "ctsNotifsControlObjects": ctsNotifsControlObjects,
       "ctsSwKeystoreFileErrNotifEnable": ctsSwKeystoreFileErrNotifEnable,
       "ctsSwKeystoreSyncFailNotifEnable": ctsSwKeystoreSyncFailNotifEnable,
       "ctsAuthzCacheFileErrNotifEnable": ctsAuthzCacheFileErrNotifEnable,
       "ctsCacheFileAccessErrNotifEnable": ctsCacheFileAccessErrNotifEnable,
       "ctsSrcEntropyFailNotifEnable": ctsSrcEntropyFailNotifEnable,
       "ctsSapRandomNumberFailNotifEnable": ctsSapRandomNumberFailNotifEnable,
       "ctsNotifsInfoObjects": ctsNotifsInfoObjects,
       "ctsFileErrNotifReason": ctsFileErrNotifReason,
       "ctsSwKeystoreSyncFailNotifReason": ctsSwKeystoreSyncFailNotifReason,
       "ctsNotifMessageString": ctsNotifMessageString,
       "ctsCriticalAuthObjects": ctsCriticalAuthObjects,
       "ctsCriticalAuthEnabled": ctsCriticalAuthEnabled,
       "ctsCriticalAuthFallback": ctsCriticalAuthFallback,
       "ctsCriticalAuthPeerSgt": ctsCriticalAuthPeerSgt,
       "ctsCriticalAuthPeerSgtTrust": ctsCriticalAuthPeerSgtTrust,
       "ctsCriticalAuthDefaultPmk": ctsCriticalAuthDefaultPmk,
       "ctsCriticalAuthViewDefaultPmk": ctsCriticalAuthViewDefaultPmk,
       "ciscoTrustSecMIBConform": ciscoTrustSecMIBConform,
       "ciscoTrustSecMIBCompliances": ciscoTrustSecMIBCompliances,
       "ciscoTrustSecMIBCompliance": ciscoTrustSecMIBCompliance,
       "ciscoTrustSecMIBCompliance2": ciscoTrustSecMIBCompliance2,
       "ciscoTrustSecMIBCompliance3": ciscoTrustSecMIBCompliance3,
       "ciscoTrustSecMIBCompliance4": ciscoTrustSecMIBCompliance4,
       "ciscoTrustSecMIBGroups": ciscoTrustSecMIBGroups,
       "ciscoTrustSecCacheGroup": ciscoTrustSecCacheGroup,
       "ciscoTrustSecSgtGroup": ciscoTrustSecSgtGroup,
       "ciscoTrustSecCredentialsGroup": ciscoTrustSecCredentialsGroup,
       "ciscoTrustSecHwKeystoreInfoGroup": ciscoTrustSecHwKeystoreInfoGroup,
       "ciscoTrustSecEnvDataGroup": ciscoTrustSecEnvDataGroup,
       "ciscoTrustSecSgtAssignmentGroup": ciscoTrustSecSgtAssignmentGroup,
       "ciscoTrustSecEnvSecGroupNameGroup": ciscoTrustSecEnvSecGroupNameGroup,
       "ciscoTrustSecSwKeystoreNotifsInfoGroup": ciscoTrustSecSwKeystoreNotifsInfoGroup,
       "ciscoTrustSecSwKeystoreNotifsControlGroup": ciscoTrustSecSwKeystoreNotifsControlGroup,
       "ciscoTrustSecSwKeystoreNotifsGroup": ciscoTrustSecSwKeystoreNotifsGroup,
       "ciscoTrustSecFileErrNotifsInfoGroup": ciscoTrustSecFileErrNotifsInfoGroup,
       "ciscoTrustSecNotifsMessageStringInfoGroup": ciscoTrustSecNotifsMessageStringInfoGroup,
       "ciscoTrustSecCacheFileNotifsControlGroup": ciscoTrustSecCacheFileNotifsControlGroup,
       "ciscoTrustSecCacheFileNotifsGroup": ciscoTrustSecCacheFileNotifsGroup,
       "ciscoTrustSecCtrDrbgNotifsControlGroup": ciscoTrustSecCtrDrbgNotifsControlGroup,
       "ciscoTrustSecCtrDrbgNotifsGroup": ciscoTrustSecCtrDrbgNotifsGroup,
       "ciscoTrustSecCrtclAuthGroup": ciscoTrustSecCrtclAuthGroup}
)
