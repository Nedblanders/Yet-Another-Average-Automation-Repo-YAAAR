# SNMP MIB module (CISCO-TRUSTSEC-SXP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TRUSTSEC-SXP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:32 2026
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

(CiscoVrfName,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoVrfName")

(CtsPassword,
 CtsPasswordEncryptionType,
 CtsSecurityGroupTag,
 CtsSxpConnectionStatus) = mibBuilder.importSymbols(
    "CISCO-TRUSTSEC-TC-MIB",
    "CtsPassword",
    "CtsPasswordEncryptionType",
    "CtsSecurityGroupTag",
    "CtsSxpConnectionStatus")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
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
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoTrustSecSxpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720)
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIB.setRevisions(
        ("2013-07-29 00:00",
         "2012-04-17 00:00",
         "2010-11-24 00:00",
         "2010-02-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIB.setLastUpdated("201307290000Z")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIB.setDescription("This MIB module is for the configuration and status query of SGT Exchange Protocol over TCP (SXPoTCP) feature of the device on the Cisco's Trusted Security (TrustSec) system. Security Group Tag (SGT) identifying its source, assigned to a packet on ingress to a TrustSec cloud, and used to determine security and other policy to be applied to it along its path through the cloud. SXPoTCP protocol extends the original SGT Exchange Protocol (SXP) protocol to enable a much wider array of deployment scenarios. This MIB uses the term SXP to refer to SXPoTCP. TrustSec secures a network fabric by authenticating and authorizing each device connecting to the network, allowing for the encryption, authentication and replay protection of data traffic on a hop by hop basis. SXP allows the deployment of RBACL, a key component of the TrustSec architecture, in the absence of TrustSec capable hardware.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoTrustSecSxpMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoTrustSecSxpMIBNotifs = _CiscoTrustSecSxpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0)
)
_CiscoTrustSecSxpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTrustSecSxpMIBObjects = _CiscoTrustSecSxpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1)
)
_CtsxSxpGlobalObjects_ObjectIdentity = ObjectIdentity
ctsxSxpGlobalObjects = _CtsxSxpGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1)
)
_CtsxSxpEnable_Type = TruthValue
_CtsxSxpEnable_Object = MibScalar
ctsxSxpEnable = _CtsxSxpEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 1),
    _CtsxSxpEnable_Type()
)
ctsxSxpEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpEnable.setDescription("This object specifies if the SXP (Security Group Tag Exchange Protocol) functionality is enabled on the device.")
_CtsxSxpConfigDefaultPasswordType_Type = CtsPasswordEncryptionType
_CtsxSxpConfigDefaultPasswordType_Object = MibScalar
ctsxSxpConfigDefaultPasswordType = _CtsxSxpConfigDefaultPasswordType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 2),
    _CtsxSxpConfigDefaultPasswordType_Type()
)
ctsxSxpConfigDefaultPasswordType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpConfigDefaultPasswordType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConfigDefaultPasswordType.setDescription("This object specifies the type of encryption used to configure ctsxSxpConfigDefaultPassword string. When read, this object will always return 'other'. Value of this object must be set in the same PDU as ctsxSxpConfigDefaultPassword. Value of this object must be specified as 'clearText', 'typeSix' or 'typeSeven' to configure a non zero length password in ctsxSxpConfigDefaultPassword. Value for this object must be 'none' if ctsxSxpConfigDefaultPassword is a zero length string.")
_CtsxSxpConfigDefaultPassword_Type = CtsPassword
_CtsxSxpConfigDefaultPassword_Object = MibScalar
ctsxSxpConfigDefaultPassword = _CtsxSxpConfigDefaultPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 3),
    _CtsxSxpConfigDefaultPassword_Type()
)
ctsxSxpConfigDefaultPassword.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpConfigDefaultPassword.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConfigDefaultPassword.setDescription("This object specifies the default password for SXP connections. The type of encryption used to configure this password is determined by ctsxSxpConfigDefaultPasswordType. When read, this object will always return a zero length string. The value of this object must be set in the same PDU as ctsxSxpConfigDefaultPasswordType. A non zero length password must be specified for this object if the value of ctsxSxpConfigDefaultPasswordType is other than 'none' or 'other'. Value for this object must be a zero length string if the value of ctsxSxpConfigDefaultPasswordType is 'none'. The purpose of this object is to only allow configuration of the default password. The ctsxSxpViewDefaultPassword object is used to display the default password.")
_CtsxSxpViewDefaultPasswordType_Type = CtsPasswordEncryptionType
_CtsxSxpViewDefaultPasswordType_Object = MibScalar
ctsxSxpViewDefaultPasswordType = _CtsxSxpViewDefaultPasswordType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 4),
    _CtsxSxpViewDefaultPasswordType_Type()
)
ctsxSxpViewDefaultPasswordType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpViewDefaultPasswordType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpViewDefaultPasswordType.setDescription("This object indicates the type of encryption in use for ctsxSxpViewDefaultPassword.")
_CtsxSxpViewDefaultPassword_Type = CtsPassword
_CtsxSxpViewDefaultPassword_Object = MibScalar
ctsxSxpViewDefaultPassword = _CtsxSxpViewDefaultPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 5),
    _CtsxSxpViewDefaultPassword_Type()
)
ctsxSxpViewDefaultPassword.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpViewDefaultPassword.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpViewDefaultPassword.setDescription("This object indicates the default password for SXP connections. The type of encryption used to display this password is determined by the object ctsxSxpViewDefaultPasswordType. The purpose of this object is to only display the password. The ctsxSxpConfigDefaultPassword object is used to configure the password.")
_CtsxSxpDefaultSourceAddrType_Type = InetAddressType
_CtsxSxpDefaultSourceAddrType_Object = MibScalar
ctsxSxpDefaultSourceAddrType = _CtsxSxpDefaultSourceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 6),
    _CtsxSxpDefaultSourceAddrType_Type()
)
ctsxSxpDefaultSourceAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpDefaultSourceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpDefaultSourceAddrType.setDescription("The type of Internet address of the default source address for SXP connections.")
_CtsxSxpDefaultSourceAddr_Type = InetAddress
_CtsxSxpDefaultSourceAddr_Object = MibScalar
ctsxSxpDefaultSourceAddr = _CtsxSxpDefaultSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 7),
    _CtsxSxpDefaultSourceAddr_Type()
)
ctsxSxpDefaultSourceAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpDefaultSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpDefaultSourceAddr.setDescription("The Internet address to be used as default source address for SXP connections. The type of this address is determined by the ctsxSxpDefaultSourceAddrType object. This address will be used as source address for SXP connections that do not have specific source-IP address configured via ctsxSxpConnSourceAddr object.")
_CtsxSxpRetryPeriod_Type = Unsigned32
_CtsxSxpRetryPeriod_Object = MibScalar
ctsxSxpRetryPeriod = _CtsxSxpRetryPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 8),
    _CtsxSxpRetryPeriod_Type()
)
ctsxSxpRetryPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpRetryPeriod.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpRetryPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpRetryPeriod.setDescription("This object specifies the amount of time after which the device will make the retry attempt for the SXP connections that are not setup successfully. A value of zero for this object indicates that the device will never try to establish connections that were not setup successfully.")
_CtsxSxpReconPeriod_Type = Unsigned32
_CtsxSxpReconPeriod_Object = MibScalar
ctsxSxpReconPeriod = _CtsxSxpReconPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 9),
    _CtsxSxpReconPeriod_Type()
)
ctsxSxpReconPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpReconPeriod.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpReconPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpReconPeriod.setDescription("This object specifies the amount of time after which system will initiate removal of SGT mappings for a reconciled connection. A value of zero for this object indicates that SGT mappings for a reconciled connection will never be deleted.")
_CtsxSxpBindingChangesLogEnable_Type = TruthValue
_CtsxSxpBindingChangesLogEnable_Object = MibScalar
ctsxSxpBindingChangesLogEnable = _CtsxSxpBindingChangesLogEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 10),
    _CtsxSxpBindingChangesLogEnable_Type()
)
ctsxSxpBindingChangesLogEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpBindingChangesLogEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpBindingChangesLogEnable.setDescription("This object specifies if the system will generate system logging messages for SXP binding changes. A value of 'false' will prevent system from generating logging messages for SXP binding changes.")
_CtsxSgtMapExpansionLimit_Type = Gauge32
_CtsxSgtMapExpansionLimit_Object = MibScalar
ctsxSgtMapExpansionLimit = _CtsxSgtMapExpansionLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 11),
    _CtsxSgtMapExpansionLimit_Type()
)
ctsxSgtMapExpansionLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionLimit.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionLimit.setDescription("This object specifies the maximum number of SGT mapping entries that can be expanded on the system. Value of zero for this object indicates that SGT mapping expansion functionality is disabled.")
_CtsxSgtMapExpansionCount_Type = Gauge32
_CtsxSgtMapExpansionCount_Object = MibScalar
ctsxSgtMapExpansionCount = _CtsxSgtMapExpansionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 12),
    _CtsxSgtMapExpansionCount_Type()
)
ctsxSgtMapExpansionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionCount.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionCount.setDescription("This object indicates the number of SGT mapping entries currently expanded on the system.")
_CtsxSxpAdminNodeId_Type = Unsigned32
_CtsxSxpAdminNodeId_Object = MibScalar
ctsxSxpAdminNodeId = _CtsxSxpAdminNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 13),
    _CtsxSxpAdminNodeId_Type()
)
ctsxSxpAdminNodeId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpAdminNodeId.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpAdminNodeId.setDescription("This object specifies the administrative SXP node ID for this system. Setting this object to a non-zero value will clear the values in ctsxSxpNodeIdInterface and ctsxSxpNodeIdIpAddrType. This object can be set only if ctsxSxpEnable is 'false'.")
_CtsxSxpNodeIdInterface_Type = InterfaceIndexOrZero
_CtsxSxpNodeIdInterface_Object = MibScalar
ctsxSxpNodeIdInterface = _CtsxSxpNodeIdInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 14),
    _CtsxSxpNodeIdInterface_Type()
)
ctsxSxpNodeIdInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpNodeIdInterface.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpNodeIdInterface.setDescription("This object specifies the interface to be used to select SXP node ID. Setting this object to a non-zero value will clear the values in ctsxSxpAdminNodeId and ctsxSxpNodeIdIpAddrType. This object can be set only if ctsxSxpEnable is 'false'.")
_CtsxSxpNodeIdIpAddrType_Type = InetAddressType
_CtsxSxpNodeIdIpAddrType_Object = MibScalar
ctsxSxpNodeIdIpAddrType = _CtsxSxpNodeIdIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 15),
    _CtsxSxpNodeIdIpAddrType_Type()
)
ctsxSxpNodeIdIpAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpNodeIdIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpNodeIdIpAddrType.setDescription("This object specifies the type of Internet address to be used to select the SXP node ID.")
_CtsxSxpNodeIdIpAddr_Type = InetAddress
_CtsxSxpNodeIdIpAddr_Object = MibScalar
ctsxSxpNodeIdIpAddr = _CtsxSxpNodeIdIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 16),
    _CtsxSxpNodeIdIpAddr_Type()
)
ctsxSxpNodeIdIpAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpNodeIdIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpNodeIdIpAddr.setDescription("This object specifies the Internet address to be used to select the SXP node ID. The type of this address is determined by ctsxSxpOperNodeIdIpAddrType object. Setting this object to a non-zero length value will clear the values in ctsxSxpAdminNodeId and ctsxSxpNodeIdInterface. This object can be set only if ctsxSxpEnable is 'false'.")
_CtsxSxpOperNodeId_Type = Unsigned32
_CtsxSxpOperNodeId_Object = MibScalar
ctsxSxpOperNodeId = _CtsxSxpOperNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 17),
    _CtsxSxpOperNodeId_Type()
)
ctsxSxpOperNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpOperNodeId.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpOperNodeId.setDescription("This object indicates the operational SXP node ID of the system.")


class _CtsxSxpSpeakerMinHoldTime_Type(Unsigned32):
    """Custom type ctsxSxpSpeakerMinHoldTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65534),
    )


_CtsxSxpSpeakerMinHoldTime_Type.__name__ = "Unsigned32"
_CtsxSxpSpeakerMinHoldTime_Object = MibScalar
ctsxSxpSpeakerMinHoldTime = _CtsxSxpSpeakerMinHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 18),
    _CtsxSxpSpeakerMinHoldTime_Type()
)
ctsxSxpSpeakerMinHoldTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpSpeakerMinHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSpeakerMinHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpSpeakerMinHoldTime.setDescription("This object specifies the global minimum hold-time for SXP connections in 'speaker' mode.")


class _CtsxSxpListenerMinHoldTime_Type(Unsigned32):
    """Custom type ctsxSxpListenerMinHoldTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65534),
    )


_CtsxSxpListenerMinHoldTime_Type.__name__ = "Unsigned32"
_CtsxSxpListenerMinHoldTime_Object = MibScalar
ctsxSxpListenerMinHoldTime = _CtsxSxpListenerMinHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 19),
    _CtsxSxpListenerMinHoldTime_Type()
)
ctsxSxpListenerMinHoldTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpListenerMinHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpListenerMinHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpListenerMinHoldTime.setDescription("This object specifies the global minimum hold-time for SXP connections in 'listener' mode. Value of this object must be lesser than ctsxSxpListenerMaxHoldTime.")


class _CtsxSxpListenerMaxHoldTime_Type(Unsigned32):
    """Custom type ctsxSxpListenerMaxHoldTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65534),
    )


_CtsxSxpListenerMaxHoldTime_Type.__name__ = "Unsigned32"
_CtsxSxpListenerMaxHoldTime_Object = MibScalar
ctsxSxpListenerMaxHoldTime = _CtsxSxpListenerMaxHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 20),
    _CtsxSxpListenerMaxHoldTime_Type()
)
ctsxSxpListenerMaxHoldTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpListenerMaxHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpListenerMaxHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpListenerMaxHoldTime.setDescription("This object specifies the global maximum hold-time for SXP connections in 'listener' mode. Value of this object must be greater than ctsxSxpListenerMinHoldTime.")


class _CtsxSxpVersionSupport_Type(Integer32):
    """Custom type ctsxSxpVersionSupport based on Integer32"""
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
        *(("unknown", 1),
          ("one", 2),
          ("two", 3),
          ("three", 4),
          ("four", 5))
    )


_CtsxSxpVersionSupport_Type.__name__ = "Integer32"
_CtsxSxpVersionSupport_Object = MibScalar
ctsxSxpVersionSupport = _CtsxSxpVersionSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 1, 21),
    _CtsxSxpVersionSupport_Type()
)
ctsxSxpVersionSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpVersionSupport.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpVersionSupport.setDescription("The highest version of SXP protocol that this device supports. 'unknown' - The SXP protocol version capability for the device is unknown. 'one' - The device supports SXP protocol up to version 1. 'two' - The device supports SXP protocol up to version 2. 'three' - The device supports SXP protocol up to version 3. 'four' - The device supports SXP protocol up to version 4.")
_CtsxSxpConnectionObjects_ObjectIdentity = ObjectIdentity
ctsxSxpConnectionObjects = _CtsxSxpConnectionObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2)
)
_CtsxSxpConnectionTable_Object = MibTable
ctsxSxpConnectionTable = _CtsxSxpConnectionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ctsxSxpConnectionTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnectionTable.setDescription("A list of SXP peers configured on this device.")
_CtsxSxpConnectionEntry_Object = MibTableRow
ctsxSxpConnectionEntry = _CtsxSxpConnectionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1)
)
ctsxSxpConnectionEntry.setIndexNames(
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnVrfName"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnPeerAddrType"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnPeerAddr"),
)
if mibBuilder.loadTexts:
    ctsxSxpConnectionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnectionEntry.setDescription("An entry containing management information of a particular SXP peers.")
_CtsxSxpConnVrfName_Type = CiscoVrfName
_CtsxSxpConnVrfName_Object = MibTableColumn
ctsxSxpConnVrfName = _CtsxSxpConnVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 1),
    _CtsxSxpConnVrfName_Type()
)
ctsxSxpConnVrfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxSxpConnVrfName.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnVrfName.setDescription("The name of the Virtual Routing and Forwarding (VRF) table associated with this SXP connection. A zero length string implies that connection will be setup in the default virtual routing and forwarding domain.")
_CtsxSxpConnPeerAddrType_Type = InetAddressType
_CtsxSxpConnPeerAddrType_Object = MibTableColumn
ctsxSxpConnPeerAddrType = _CtsxSxpConnPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 2),
    _CtsxSxpConnPeerAddrType_Type()
)
ctsxSxpConnPeerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxSxpConnPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnPeerAddrType.setDescription("The type of Internet address of the peer SXP device.")


class _CtsxSxpConnPeerAddr_Type(InetAddress):
    """Custom type ctsxSxpConnPeerAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtsxSxpConnPeerAddr_Type.__name__ = "InetAddress"
_CtsxSxpConnPeerAddr_Object = MibTableColumn
ctsxSxpConnPeerAddr = _CtsxSxpConnPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 3),
    _CtsxSxpConnPeerAddr_Type()
)
ctsxSxpConnPeerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxSxpConnPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnPeerAddr.setDescription("The Internet address of the SXP peer device. The type of this address is determined by the value of ctsxSxpConnPeerAddrType object.")


class _CtsxSxpConnSourceAddrType_Type(InetAddressType):
    """Custom type ctsxSxpConnSourceAddrType based on InetAddressType"""
    defaultValue = 0


_CtsxSxpConnSourceAddrType_Type.__name__ = "InetAddressType"
_CtsxSxpConnSourceAddrType_Object = MibTableColumn
ctsxSxpConnSourceAddrType = _CtsxSxpConnSourceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 4),
    _CtsxSxpConnSourceAddrType_Type()
)
ctsxSxpConnSourceAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnSourceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnSourceAddrType.setDescription("The type of source Internet address that is configured for this SXP connection.")


class _CtsxSxpConnSourceAddr_Type(InetAddress):
    """Custom type ctsxSxpConnSourceAddr based on InetAddress"""
    defaultValue = OctetString("")


_CtsxSxpConnSourceAddr_Type.__name__ = "InetAddress"
_CtsxSxpConnSourceAddr_Object = MibTableColumn
ctsxSxpConnSourceAddr = _CtsxSxpConnSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 5),
    _CtsxSxpConnSourceAddr_Type()
)
ctsxSxpConnSourceAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnSourceAddr.setDescription("The source Internet address configured for this SXP connection. The type of this address is determined by the value of ctsxSxpConnSourceAddrType object. When specified, value of this object takes precedence over the ctsxSxpDefaultSourceAddr object.")
_CtsxSxpConnOperSourceAddrType_Type = InetAddressType
_CtsxSxpConnOperSourceAddrType_Object = MibTableColumn
ctsxSxpConnOperSourceAddrType = _CtsxSxpConnOperSourceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 6),
    _CtsxSxpConnOperSourceAddrType_Type()
)
ctsxSxpConnOperSourceAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnOperSourceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnOperSourceAddrType.setDescription("The type of source Internet address that is in in use for this SXP connection.")
_CtsxSxpConnOperSourceAddr_Type = InetAddress
_CtsxSxpConnOperSourceAddr_Object = MibTableColumn
ctsxSxpConnOperSourceAddr = _CtsxSxpConnOperSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 7),
    _CtsxSxpConnOperSourceAddr_Type()
)
ctsxSxpConnOperSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnOperSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnOperSourceAddr.setDescription("The source Internet address that is in use for this SXP connection. The type of this address is determined by the value of ctsxSxpConnSourceAddrType object.")


class _CtsxSxpConnPasswordUsed_Type(Integer32):
    """Custom type ctsxSxpConnPasswordUsed based on Integer32"""
    defaultValue = 1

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
          ("default", 2),
          ("connectionSpecific", 3))
    )


_CtsxSxpConnPasswordUsed_Type.__name__ = "Integer32"
_CtsxSxpConnPasswordUsed_Object = MibTableColumn
ctsxSxpConnPasswordUsed = _CtsxSxpConnPasswordUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 8),
    _CtsxSxpConnPasswordUsed_Type()
)
ctsxSxpConnPasswordUsed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnPasswordUsed.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnPasswordUsed.setDescription("This object specifies the type of password to be used for this SXP connection. 'none' - No password required for the SXP connection. 'default' - The default password which is specified by the object ctsxSxpViewDefaultPassword, will be used for the SXP connection. 'connectionSpecific' - The password specified by the ctsxSxpConnViewPassword object will be used for the connection.")


class _CtsxSxpConnConfigPasswordType_Type(CtsPasswordEncryptionType):
    """Custom type ctsxSxpConnConfigPasswordType based on CtsPasswordEncryptionType"""
    defaultValue = 2


_CtsxSxpConnConfigPasswordType_Type.__name__ = "CtsPasswordEncryptionType"
_CtsxSxpConnConfigPasswordType_Object = MibTableColumn
ctsxSxpConnConfigPasswordType = _CtsxSxpConnConfigPasswordType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 9),
    _CtsxSxpConnConfigPasswordType_Type()
)
ctsxSxpConnConfigPasswordType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnConfigPasswordType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnConfigPasswordType.setDescription("This object specifies the type of encryption used to configure ctsxSxpConnConfigPassword string. When read, this object will always return 'other'. Value for this object may be specified as 'clearText', 'typeSix' or 'typeSeven' if the value of the object ctsxSxpConnPasswordUsed is 'connectionSpecific'. Value for this object may not be specified if the value of ctsxSxpConnPasswordUsed is other than 'connectionSpecific'.")


class _CtsxSxpConnConfigPassword_Type(CtsPassword):
    """Custom type ctsxSxpConnConfigPassword based on CtsPassword"""
    defaultValue = OctetString("")


_CtsxSxpConnConfigPassword_Type.__name__ = "CtsPassword"
_CtsxSxpConnConfigPassword_Object = MibTableColumn
ctsxSxpConnConfigPassword = _CtsxSxpConnConfigPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 10),
    _CtsxSxpConnConfigPassword_Type()
)
ctsxSxpConnConfigPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnConfigPassword.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnConfigPassword.setDescription("This object is used to specify the password for this connection. The type of encryption used to configure this password is determined by ctsxSxpConnConfigPasswordType. When read, this object will always return a zero length string. A non zero length password must be specified for this object if the value of ctsxSxpConnConfigPasswordType is other than 'none' or 'other'. A value for this object may not be specified if the value of ctsxSxpConnPasswordUsed is other than 'connectionSpecific'. The purpose of this object is to only allow configuration of the password. The ctsxSxpConnViewPassword object is used to display the password.")
_CtsxSxpConnViewPasswordType_Type = CtsPasswordEncryptionType
_CtsxSxpConnViewPasswordType_Object = MibTableColumn
ctsxSxpConnViewPasswordType = _CtsxSxpConnViewPasswordType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 11),
    _CtsxSxpConnViewPasswordType_Type()
)
ctsxSxpConnViewPasswordType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnViewPasswordType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnViewPasswordType.setDescription("This object indicates the type of encryption in use for ctsxSxpConnViewPassword.")
_CtsxSxpConnViewPassword_Type = CtsPassword
_CtsxSxpConnViewPassword_Object = MibTableColumn
ctsxSxpConnViewPassword = _CtsxSxpConnViewPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 12),
    _CtsxSxpConnViewPassword_Type()
)
ctsxSxpConnViewPassword.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnViewPassword.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnViewPassword.setDescription("This object indicates the password associated with this connection. The type of encryption used to display this password is determined by the object ctsxSxpConnViewPasswordType. The purpose of this object is to only display the password. The ctsxSxpConnConfigPassword object is used to configure the password.")


class _CtsxSxpConnModeLocation_Type(Integer32):
    """Custom type ctsxSxpConnModeLocation based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("local", 1),
          ("peer", 2))
    )


_CtsxSxpConnModeLocation_Type.__name__ = "Integer32"
_CtsxSxpConnModeLocation_Object = MibTableColumn
ctsxSxpConnModeLocation = _CtsxSxpConnModeLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 13),
    _CtsxSxpConnModeLocation_Type()
)
ctsxSxpConnModeLocation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnModeLocation.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnModeLocation.setDescription("This object specifies if ctsxSxpConnMode is applicable for local or the peer device. A value of 'local' indicates that ctsxSxpConnMode applies to the local device in this SXP connection. A value of 'peer' indicates that ctsxSxpConnMode applies to the peer device in this SXP connection.")


class _CtsxSxpConnMode_Type(Integer32):
    """Custom type ctsxSxpConnMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("speaker", 1),
          ("listener", 2),
          ("both", 3))
    )


_CtsxSxpConnMode_Type.__name__ = "Integer32"
_CtsxSxpConnMode_Object = MibTableColumn
ctsxSxpConnMode = _CtsxSxpConnMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 14),
    _CtsxSxpConnMode_Type()
)
ctsxSxpConnMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnMode.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnMode.setDescription("This object specifies the device mode of this SXP connection. A value of 'speaker' indicates that device will acts as the speaker in this SXP connection. A value of 'listener' indicates that device will acts as the listener in this SXP connection. A value of 'both' indicates that device will acts as both speaker and listener making it a Bi-directional SXP connection.")
_CtsxSxpConnInstance_Type = Unsigned32
_CtsxSxpConnInstance_Object = MibTableColumn
ctsxSxpConnInstance = _CtsxSxpConnInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 15),
    _CtsxSxpConnInstance_Type()
)
ctsxSxpConnInstance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnInstance.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnInstance.setDescription("This object indicates the instance number associated with this SXP connection. The instance number is used to identify stale SGT mappings which need to be removed from the system.")
_CtsxSxpConnStatusLastChange_Type = Unsigned32
_CtsxSxpConnStatusLastChange_Object = MibTableColumn
ctsxSxpConnStatusLastChange = _CtsxSxpConnStatusLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 16),
    _CtsxSxpConnStatusLastChange_Type()
)
ctsxSxpConnStatusLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnStatusLastChange.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnStatusLastChange.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpConnStatusLastChange.setDescription("The amount of time elapsed since change in status of this SXP connection.")
_CtsxSxpConnStatus_Type = CtsSxpConnectionStatus
_CtsxSxpConnStatus_Object = MibTableColumn
ctsxSxpConnStatus = _CtsxSxpConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 17),
    _CtsxSxpConnStatus_Type()
)
ctsxSxpConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnStatus.setDescription("This object indicates the status of this SXP connection. When the corresponding instance value of ctsxSxpConnMode is 'both', this object indicates the status of 'speaker' and ctsxSxpConnBiDirListenerStatus indicates the status of 'listener'.")
_CtsxSxpVrfId_Type = Unsigned32
_CtsxSxpVrfId_Object = MibTableColumn
ctsxSxpVrfId = _CtsxSxpVrfId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 18),
    _CtsxSxpVrfId_Type()
)
ctsxSxpVrfId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpVrfId.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpVrfId.setDescription("The numerical identifier associated with ctsxSxpConnVrfName.")


class _CtsxSxpConnStorageType_Type(StorageType):
    """Custom type ctsxSxpConnStorageType based on StorageType"""
    defaultValue = 2


_CtsxSxpConnStorageType_Type.__name__ = "StorageType"
_CtsxSxpConnStorageType_Object = MibTableColumn
ctsxSxpConnStorageType = _CtsxSxpConnStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 19),
    _CtsxSxpConnStorageType_Type()
)
ctsxSxpConnStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnStorageType.setDescription("The storage type of this conceptual row.")
_CtsxSxpConnRowStatus_Type = RowStatus
_CtsxSxpConnRowStatus_Object = MibTableColumn
ctsxSxpConnRowStatus = _CtsxSxpConnRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 20),
    _CtsxSxpConnRowStatus_Type()
)
ctsxSxpConnRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnRowStatus.setDescription("The status of this conceptual row. Once a row becomes active, only the value in ctsxSxpConnModeLocation, ctsxSxpConnMode ctsxSxpConnSpeakerMinHoldTime, ctsxSxpConnListenerMinHoldTime, and ctsxSxpConnListenerMaxHoldTime within each a row can be modified.")


class _CtsxSxpConnVersion_Type(Integer32):
    """Custom type ctsxSxpConnVersion based on Integer32"""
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
        *(("unknown", 1),
          ("one", 2),
          ("two", 3),
          ("three", 4),
          ("four", 5))
    )


_CtsxSxpConnVersion_Type.__name__ = "Integer32"
_CtsxSxpConnVersion_Object = MibTableColumn
ctsxSxpConnVersion = _CtsxSxpConnVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 21),
    _CtsxSxpConnVersion_Type()
)
ctsxSxpConnVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnVersion.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnVersion.setDescription("The version of SXP protocol in use for this connection. 'unknown' - Version of SXP protocol for this connection is unknown. 'one' - Connection is using version 1 of the SXP protocol. 'two' - Connection is using version 2 of the SXP protocol. 'three' - Connection is using version 3 of the SXP protocol. 'four' - Connection is using version 4 of the SXP protocol.")


class _CtsxSxpConnSpeakerMinHoldTime_Type(Unsigned32):
    """Custom type ctsxSxpConnSpeakerMinHoldTime based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 65534),
        ValueRangeConstraint(65535, 65535),
    )


_CtsxSxpConnSpeakerMinHoldTime_Type.__name__ = "Unsigned32"
_CtsxSxpConnSpeakerMinHoldTime_Object = MibTableColumn
ctsxSxpConnSpeakerMinHoldTime = _CtsxSxpConnSpeakerMinHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 22),
    _CtsxSxpConnSpeakerMinHoldTime_Type()
)
ctsxSxpConnSpeakerMinHoldTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnSpeakerMinHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnSpeakerMinHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpConnSpeakerMinHoldTime.setDescription("This object specifies the minimum hold-time for this SXP connection when the device is acting as 'speaker'. Setting the object to zero indicates that the global value ctsxSxpSpeakerMinHoldTime will be used for the connection. Setting the object to 65535 indicates that the hold-time functionality has been disabled for the connection. Value of this object must be 65535 if the corresponding instance value of ctsxSxpConnListenerMinHoldTime is 65535. Value of this object should be ignored and can not be set if the corresponding instance values of ctsxSxpConnModeLocation is 'local' and ctsxSxpConnMode is 'listener' or ctsxSxpConnModeLocation is 'peer' and ctsxSxpConnMode is 'speaker'. Value of this object should be ignored and can not be set if the corresponding instance value of ctsxSxpConnMode is 'both'.")


class _CtsxSxpConnListenerMinHoldTime_Type(Unsigned32):
    """Custom type ctsxSxpConnListenerMinHoldTime based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 65534),
        ValueRangeConstraint(65535, 65535),
    )


_CtsxSxpConnListenerMinHoldTime_Type.__name__ = "Unsigned32"
_CtsxSxpConnListenerMinHoldTime_Object = MibTableColumn
ctsxSxpConnListenerMinHoldTime = _CtsxSxpConnListenerMinHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 23),
    _CtsxSxpConnListenerMinHoldTime_Type()
)
ctsxSxpConnListenerMinHoldTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnListenerMinHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnListenerMinHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpConnListenerMinHoldTime.setDescription("This object specifies the minimum hold-time for this SXP connection when the device is acting as 'listener'. Value of this object must be lesser than ctsxSxpConnListenerMaxHoldTime. Setting the object to zero indicates that the global value ctsxSxpListenerMinHoldTime will be used for the connection. Value of this object must be zero if the value of corresponding instance value of ctsxSxpConnListenerMaxHoldTime is zero. Setting the object to 65535 indicates that hold-time functionality has been disabled for the connection. Value of this object must be 65535 if the corresponding instance value of ctsxSxpConnListenerMaxHoldTime is 65535. Value of this object should be ignored and can not be set if the corresponding instance value of ctsxSxpConnModeLocation is 'local' and ctsxSxpConnMode is 'speaker' or ctsxSxpConnModeLocation is 'peer' and ctsxSxpConnMode is 'listener'. Value of this object should be ignored and can not be set if the value of ctsxSxpConnMode is 'both'.")


class _CtsxSxpConnListenerMaxHoldTime_Type(Unsigned32):
    """Custom type ctsxSxpConnListenerMaxHoldTime based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 65534),
        ValueRangeConstraint(65535, 65535),
    )


_CtsxSxpConnListenerMaxHoldTime_Type.__name__ = "Unsigned32"
_CtsxSxpConnListenerMaxHoldTime_Object = MibTableColumn
ctsxSxpConnListenerMaxHoldTime = _CtsxSxpConnListenerMaxHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 24),
    _CtsxSxpConnListenerMaxHoldTime_Type()
)
ctsxSxpConnListenerMaxHoldTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsxSxpConnListenerMaxHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnListenerMaxHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpConnListenerMaxHoldTime.setDescription("This object specifies the maximum hold-time for this SXP connection when the device is acting as 'listener'. Value of this object must be greater than ctsxSxpConnListenerMinHoldTime. Setting the object to zero indicates that the global value ctsxSxpListenerMaxHoldTime will be used for the connection. Value of this object must be zero if the corresponding instance value of ctsxSxpConnListenerMinHoldTime is zero. Setting the object to 65535 indicates that hold-time functionality has been disabled for the connection. Value of this object must be 65535 if the corresponding instance value ctsxSxpConnListenerMinHoldTime is 65535. Value of this object should be ignored and can not be set if the corresponding instance value of ctsxSxpConnModeLocation is 'local' and ctsxSxpConnMode is 'speaker' or ctsxSxpConnModeLocation is 'peer' and ctsxSxpConnMode is 'listener'. Value of this object should be ignored and can not be set if the value of ctsxSxpConnMode is 'both'.")
_CtsxSxpConnHoldTime_Type = Unsigned32
_CtsxSxpConnHoldTime_Object = MibTableColumn
ctsxSxpConnHoldTime = _CtsxSxpConnHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 25),
    _CtsxSxpConnHoldTime_Type()
)
ctsxSxpConnHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpConnHoldTime.setDescription("This object indicates the hold-time in use for this SXP connection. A value of 0 indicates that hold-time functionality has been disabled for this connection. When the corresponding instance value of ctsxSxpConnMode is 'both', this object indicates the hold-time in use by the 'speaker' and ctsxSxpConnBiDirListenerHoldTime indicates the hold-time in use by the 'listener'.")


class _CtsxSxpConnCapability_Type(Bits):
    """Custom type ctsxSxpConnCapability based on Bits"""
    namedValues = NamedValues(
        *(("ipv4", 0),
          ("ipv6", 1),
          ("subnet", 2))
    )

_CtsxSxpConnCapability_Type.__name__ = "Bits"
_CtsxSxpConnCapability_Object = MibTableColumn
ctsxSxpConnCapability = _CtsxSxpConnCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 26),
    _CtsxSxpConnCapability_Type()
)
ctsxSxpConnCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnCapability.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnCapability.setDescription("This object indicates the capability of SXP connection.")
_CtsxSxpConnBiDirListenerStatus_Type = CtsSxpConnectionStatus
_CtsxSxpConnBiDirListenerStatus_Object = MibTableColumn
ctsxSxpConnBiDirListenerStatus = _CtsxSxpConnBiDirListenerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 27),
    _CtsxSxpConnBiDirListenerStatus_Type()
)
ctsxSxpConnBiDirListenerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnBiDirListenerStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnBiDirListenerStatus.setDescription("This object indicates the status of 'listener' for this Bi-directional SXP connection. Value of this object should be ignored if the corresponding instance value of ctsxSxpConnMode is not 'both'.")
_CtsxSxpConnBiDirListenerHoldTime_Type = Unsigned32
_CtsxSxpConnBiDirListenerHoldTime_Object = MibTableColumn
ctsxSxpConnBiDirListenerHoldTime = _CtsxSxpConnBiDirListenerHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 2, 1, 1, 28),
    _CtsxSxpConnBiDirListenerHoldTime_Type()
)
ctsxSxpConnBiDirListenerHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpConnBiDirListenerHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnBiDirListenerHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsxSxpConnBiDirListenerHoldTime.setDescription("This object indicates the hold-time in use by the listener for this Bi-directional SXP connection. Value of this object should be ignored if the corresponding instance value of ctsxSxpConnMode is not 'both'.")
_CtsxSxpSgtObjects_ObjectIdentity = ObjectIdentity
ctsxSxpSgtObjects = _CtsxSxpSgtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3)
)
_CtsxIpSgtMappingTable_Object = MibTable
ctsxIpSgtMappingTable = _CtsxIpSgtMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ctsxIpSgtMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingTable.setDescription("A list of SGT mappings learnt by this device. If the value of ctsxSxpConnVersion is 'three' or above, this table populates entries for all mapping addresses without prefix. Addresses with prefix are not populated in this table. ctsxSxpSgtMapTable should be used in such case.")
_CtsxIpSgtMappingEntry_Object = MibTableRow
ctsxIpSgtMappingEntry = _CtsxIpSgtMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1)
)
ctsxIpSgtMappingEntry.setIndexNames(
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingVrfId"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingAddrType"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingAddr"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingPeerAddrType"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingPeerAddr"),
)
if mibBuilder.loadTexts:
    ctsxIpSgtMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingEntry.setDescription("An entry containing management information about SGT mapping learnt by this device. An entry will be created for each SGT mappings the device learns via SXP. An entry will be deleted if SXP connection from where the SGT mappings was learnt is disconnected.")
_CtsxIpSgtMappingVrfId_Type = Unsigned32
_CtsxIpSgtMappingVrfId_Object = MibTableColumn
ctsxIpSgtMappingVrfId = _CtsxIpSgtMappingVrfId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1, 1),
    _CtsxIpSgtMappingVrfId_Type()
)
ctsxIpSgtMappingVrfId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingVrfId.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingVrfId.setDescription("The VRF number identifying the VRF where this SGT mapping was learnt.")
_CtsxIpSgtMappingAddrType_Type = InetAddressType
_CtsxIpSgtMappingAddrType_Object = MibTableColumn
ctsxIpSgtMappingAddrType = _CtsxIpSgtMappingAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1, 2),
    _CtsxIpSgtMappingAddrType_Type()
)
ctsxIpSgtMappingAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingAddrType.setDescription("The type of IP address in this SGT mapping.")


class _CtsxIpSgtMappingAddr_Type(InetAddress):
    """Custom type ctsxIpSgtMappingAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CtsxIpSgtMappingAddr_Type.__name__ = "InetAddress"
_CtsxIpSgtMappingAddr_Object = MibTableColumn
ctsxIpSgtMappingAddr = _CtsxIpSgtMappingAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1, 3),
    _CtsxIpSgtMappingAddr_Type()
)
ctsxIpSgtMappingAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingAddr.setDescription("The IP address in this SGT mapping. The type of this address is determined by the value of ctsxIpSgtMappingAddrType object.")
_CtsxIpSgtMappingPeerAddrType_Type = InetAddressType
_CtsxIpSgtMappingPeerAddrType_Object = MibTableColumn
ctsxIpSgtMappingPeerAddrType = _CtsxIpSgtMappingPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1, 4),
    _CtsxIpSgtMappingPeerAddrType_Type()
)
ctsxIpSgtMappingPeerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingPeerAddrType.setDescription("The type of IP address of the SXP peer device from where this SGT mapping was learnt.")


class _CtsxIpSgtMappingPeerAddr_Type(InetAddress):
    """Custom type ctsxIpSgtMappingPeerAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CtsxIpSgtMappingPeerAddr_Type.__name__ = "InetAddress"
_CtsxIpSgtMappingPeerAddr_Object = MibTableColumn
ctsxIpSgtMappingPeerAddr = _CtsxIpSgtMappingPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1, 5),
    _CtsxIpSgtMappingPeerAddr_Type()
)
ctsxIpSgtMappingPeerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingPeerAddr.setDescription("The IP address of the peer SXP device from where this SGT mapping was learnt. The type of this address is determined by the value of ctsxIpSgtMappingPeerAddrType object.")
_CtsxIpSgtMappingSgt_Type = CtsSecurityGroupTag
_CtsxIpSgtMappingSgt_Object = MibTableColumn
ctsxIpSgtMappingSgt = _CtsxIpSgtMappingSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1, 6),
    _CtsxIpSgtMappingSgt_Type()
)
ctsxIpSgtMappingSgt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingSgt.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingSgt.setDescription("The Security Group Tag (SGT) in this SGT mapping. ctsxIpSgtMappingAddr represents the IP address associated with this SGT.")
_CtsxIpSgtMappingInstance_Type = Unsigned32
_CtsxIpSgtMappingInstance_Object = MibTableColumn
ctsxIpSgtMappingInstance = _CtsxIpSgtMappingInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1, 7),
    _CtsxIpSgtMappingInstance_Type()
)
ctsxIpSgtMappingInstance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingInstance.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingInstance.setDescription("This object indicates the instance number of the SXP connection from where this SGT mapping was learnt. The instance number is used to determine if an SGT mapping entry is stale and needs to be removed from the system.")
_CtsxIpSgtMappingVrfName_Type = CiscoVrfName
_CtsxIpSgtMappingVrfName_Object = MibTableColumn
ctsxIpSgtMappingVrfName = _CtsxIpSgtMappingVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1, 8),
    _CtsxIpSgtMappingVrfName_Type()
)
ctsxIpSgtMappingVrfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingVrfName.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingVrfName.setDescription("The name of the VRF identified by ctsxIpSgtMappingVrfId.")


class _CtsxIpSgtMappingStatus_Type(Integer32):
    """Custom type ctsxIpSgtMappingStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("active", 2))
    )


_CtsxIpSgtMappingStatus_Type.__name__ = "Integer32"
_CtsxIpSgtMappingStatus_Object = MibTableColumn
ctsxIpSgtMappingStatus = _CtsxIpSgtMappingStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 1, 1, 9),
    _CtsxIpSgtMappingStatus_Type()
)
ctsxIpSgtMappingStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingStatus.setDescription("This object indicates the status of this SGT mapping. 'other' - Any other state no covered by below enumerations. 'active' - The SGT mapping is currently active.")
_CtsxSxpSgtMapTable_Object = MibTable
ctsxSxpSgtMapTable = _CtsxSxpSgtMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ctsxSxpSgtMapTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapTable.setDescription("A list of SGT mappings learnt by this device.")
_CtsxSxpSgtMapEntry_Object = MibTableRow
ctsxSxpSgtMapEntry = _CtsxSxpSgtMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1)
)
ctsxSxpSgtMapEntry.setIndexNames(
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapVrfId"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapAddrType"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapAddr"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapAddrPrefixLength"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapPeerAddrType"),
    (0, "CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapPeerAddr"),
)
if mibBuilder.loadTexts:
    ctsxSxpSgtMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapEntry.setDescription("An entry containing management information about SGT mapping learnt by this device. An entry will be created for each of the SGT mappings the device learns via SXP. An entry will be deleted if SXP connection from where the SGT mappings was learnt is disconnected.")
_CtsxSxpSgtMapVrfId_Type = Unsigned32
_CtsxSxpSgtMapVrfId_Object = MibTableColumn
ctsxSxpSgtMapVrfId = _CtsxSxpSgtMapVrfId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 1),
    _CtsxSxpSgtMapVrfId_Type()
)
ctsxSxpSgtMapVrfId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapVrfId.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapVrfId.setDescription("The VRF number identifying the VRF where this SGT mapping was learnt.")
_CtsxSxpSgtMapAddrType_Type = InetAddressType
_CtsxSxpSgtMapAddrType_Object = MibTableColumn
ctsxSxpSgtMapAddrType = _CtsxSxpSgtMapAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 2),
    _CtsxSxpSgtMapAddrType_Type()
)
ctsxSxpSgtMapAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapAddrType.setDescription("The type of address in this SGT mapping.")


class _CtsxSxpSgtMapAddr_Type(InetAddress):
    """Custom type ctsxSxpSgtMapAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CtsxSxpSgtMapAddr_Type.__name__ = "InetAddress"
_CtsxSxpSgtMapAddr_Object = MibTableColumn
ctsxSxpSgtMapAddr = _CtsxSxpSgtMapAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 3),
    _CtsxSxpSgtMapAddr_Type()
)
ctsxSxpSgtMapAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapAddr.setDescription("The address in this SGT mapping. The type of this address is determined by the value of ctsxSxpSgtMapAddrType object.")
_CtsxSxpSgtMapAddrPrefixLength_Type = InetAddressPrefixLength
_CtsxSxpSgtMapAddrPrefixLength_Object = MibTableColumn
ctsxSxpSgtMapAddrPrefixLength = _CtsxSxpSgtMapAddrPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 4),
    _CtsxSxpSgtMapAddrPrefixLength_Type()
)
ctsxSxpSgtMapAddrPrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapAddrPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapAddrPrefixLength.setDescription("This object indicates the length of the prefix associated with ctsxSxpSgtMapAddr. This object is always interpreted with the value of ctsxSxpSgtMapAddrType object.")
_CtsxSxpSgtMapPeerAddrType_Type = InetAddressType
_CtsxSxpSgtMapPeerAddrType_Object = MibTableColumn
ctsxSxpSgtMapPeerAddrType = _CtsxSxpSgtMapPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 5),
    _CtsxSxpSgtMapPeerAddrType_Type()
)
ctsxSxpSgtMapPeerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapPeerAddrType.setDescription("The type of address of the SXP peer device from where this SGT mapping was learnt.")


class _CtsxSxpSgtMapPeerAddr_Type(InetAddress):
    """Custom type ctsxSxpSgtMapPeerAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CtsxSxpSgtMapPeerAddr_Type.__name__ = "InetAddress"
_CtsxSxpSgtMapPeerAddr_Object = MibTableColumn
ctsxSxpSgtMapPeerAddr = _CtsxSxpSgtMapPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 6),
    _CtsxSxpSgtMapPeerAddr_Type()
)
ctsxSxpSgtMapPeerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapPeerAddr.setDescription("The address of the peer SXP device from where this SGT mapping was learnt. The type of this address is determined by the value of ctsxSxpSgtMapPeerAddrType object.")
_CtsxSxpSgtMapSgt_Type = CtsSecurityGroupTag
_CtsxSxpSgtMapSgt_Object = MibTableColumn
ctsxSxpSgtMapSgt = _CtsxSxpSgtMapSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 7),
    _CtsxSxpSgtMapSgt_Type()
)
ctsxSxpSgtMapSgt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapSgt.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapSgt.setDescription("The Security Group Tag (SGT) in this SGT mapping. ctsxSxpSgtMapAddr represents the address associated with this SGT.")
_CtsxSxpSgtMapInstance_Type = Unsigned32
_CtsxSxpSgtMapInstance_Object = MibTableColumn
ctsxSxpSgtMapInstance = _CtsxSxpSgtMapInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 8),
    _CtsxSxpSgtMapInstance_Type()
)
ctsxSxpSgtMapInstance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapInstance.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapInstance.setDescription("This object indicates the instance number of the SXP connection from where this SGT binding was learnt. The instance number is used to determine if an SGT mapping entry is stale and needs to be removed from the system.")
_CtsxSxpSgtMapVrfName_Type = CiscoVrfName
_CtsxSxpSgtMapVrfName_Object = MibTableColumn
ctsxSxpSgtMapVrfName = _CtsxSxpSgtMapVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 9),
    _CtsxSxpSgtMapVrfName_Type()
)
ctsxSxpSgtMapVrfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapVrfName.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapVrfName.setDescription("The name of the VRF identified by ctsxEnahncedSgtMapVrfId.")
_CtsxSxpSgtMapPeerSeq_Type = OctetString
_CtsxSxpSgtMapPeerSeq_Object = MibTableColumn
ctsxSxpSgtMapPeerSeq = _CtsxSxpSgtMapPeerSeq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 10),
    _CtsxSxpSgtMapPeerSeq_Type()
)
ctsxSxpSgtMapPeerSeq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapPeerSeq.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapPeerSeq.setDescription("The Peer Sequence associated with this SGT mapping entry. It is a sequence of node IDs though which SGT mapping has traversed. Each node ID is 4 octets long. The octets 1 to 4 represent the first node ID in the sequence, octets 5 to 8 represent the second node ID in the sequence and so on.")


class _CtsxSxpSgtMapStatus_Type(Integer32):
    """Custom type ctsxSxpSgtMapStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("active", 2))
    )


_CtsxSxpSgtMapStatus_Type.__name__ = "Integer32"
_CtsxSxpSgtMapStatus_Object = MibTableColumn
ctsxSxpSgtMapStatus = _CtsxSxpSgtMapStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 3, 2, 1, 11),
    _CtsxSxpSgtMapStatus_Type()
)
ctsxSxpSgtMapStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapStatus.setDescription("This object indicates the status of this SGT mapping. 'other' - Any other state no covered by below enumerations. 'active' - The SGT mapping is currently active.")
_CiscoTrustSecSxpMIBNotifsControl_ObjectIdentity = ObjectIdentity
ciscoTrustSecSxpMIBNotifsControl = _CiscoTrustSecSxpMIBNotifsControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4)
)
_CtsxSxpConnSourceAddrErrNotifEnable_Type = TruthValue
_CtsxSxpConnSourceAddrErrNotifEnable_Object = MibScalar
ctsxSxpConnSourceAddrErrNotifEnable = _CtsxSxpConnSourceAddrErrNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4, 1),
    _CtsxSxpConnSourceAddrErrNotifEnable_Type()
)
ctsxSxpConnSourceAddrErrNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpConnSourceAddrErrNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnSourceAddrErrNotifEnable.setDescription("This object specifies whether the system generates the ctsxSxpConnSourceAddrErrNotif. A value of 'false' will prevent ctsxSxpConnSourceAddrErrNotif notifications from being generated by this system.")
_CtsxSxpMsgParseErrNotifEnable_Type = TruthValue
_CtsxSxpMsgParseErrNotifEnable_Object = MibScalar
ctsxSxpMsgParseErrNotifEnable = _CtsxSxpMsgParseErrNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4, 2),
    _CtsxSxpMsgParseErrNotifEnable_Type()
)
ctsxSxpMsgParseErrNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpMsgParseErrNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpMsgParseErrNotifEnable.setDescription("This object specifies whether the system generates the ctsxSxpMsgParseErrNotif. A value of 'false' will prevent ctsxSxpMsgParseErrNotif notifications from being generated by this system.")
_CtsxSxpConnConfigErrNotifEnable_Type = TruthValue
_CtsxSxpConnConfigErrNotifEnable_Object = MibScalar
ctsxSxpConnConfigErrNotifEnable = _CtsxSxpConnConfigErrNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4, 3),
    _CtsxSxpConnConfigErrNotifEnable_Type()
)
ctsxSxpConnConfigErrNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpConnConfigErrNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnConfigErrNotifEnable.setDescription("This object specifies whether the system generates the ctsxSxpConnConfigErrNotif. A value of 'false' will prevent ctsxSxpConnConfigErrNotif notifications from being generated by this system.")
_CtsxSxpBindingErrNotifEnable_Type = TruthValue
_CtsxSxpBindingErrNotifEnable_Object = MibScalar
ctsxSxpBindingErrNotifEnable = _CtsxSxpBindingErrNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4, 4),
    _CtsxSxpBindingErrNotifEnable_Type()
)
ctsxSxpBindingErrNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpBindingErrNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpBindingErrNotifEnable.setDescription("This object specifies whether the system generates the ctsxSxpBindingErrNotif. A value of 'false' will prevent ctsxSxpBindingErrNotif notifications from being generated by this system.")
_CtsxSxpConnUpNotifEnable_Type = TruthValue
_CtsxSxpConnUpNotifEnable_Object = MibScalar
ctsxSxpConnUpNotifEnable = _CtsxSxpConnUpNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4, 5),
    _CtsxSxpConnUpNotifEnable_Type()
)
ctsxSxpConnUpNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpConnUpNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnUpNotifEnable.setDescription("This object specifies whether the system generates the ctsxSxpConnUpNotif. A value of 'false' will prevent ctsxSxpConnUpNotif notifications from being generated by this system.")
_CtsxSxpConnDownNotifEnable_Type = TruthValue
_CtsxSxpConnDownNotifEnable_Object = MibScalar
ctsxSxpConnDownNotifEnable = _CtsxSxpConnDownNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4, 6),
    _CtsxSxpConnDownNotifEnable_Type()
)
ctsxSxpConnDownNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpConnDownNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnDownNotifEnable.setDescription("This object specifies whether the system generates the ctsxSxpConnDownNotif. A value of 'false' will prevent ctsxSxpConnDownNotif notifications from being generated by this system.")
_CtsxSxpExpansionFailNotifEnable_Type = TruthValue
_CtsxSxpExpansionFailNotifEnable_Object = MibScalar
ctsxSxpExpansionFailNotifEnable = _CtsxSxpExpansionFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4, 7),
    _CtsxSxpExpansionFailNotifEnable_Type()
)
ctsxSxpExpansionFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpExpansionFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpExpansionFailNotifEnable.setDescription("This object specifies whether the system generates the ctsxSxpExpansionFailNotif. A value of 'false' will prevent ctsxSxpExpansionFailNotif notifications from being generated by this system.")
_CtsxSxpOperNodeIdChangeNotifEnable_Type = TruthValue
_CtsxSxpOperNodeIdChangeNotifEnable_Object = MibScalar
ctsxSxpOperNodeIdChangeNotifEnable = _CtsxSxpOperNodeIdChangeNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4, 8),
    _CtsxSxpOperNodeIdChangeNotifEnable_Type()
)
ctsxSxpOperNodeIdChangeNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpOperNodeIdChangeNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpOperNodeIdChangeNotifEnable.setDescription("This object specifies whether the system generates the ctsxSxpOperNodeIdChangeNotif. A value of 'false' will prevent ctsxSxpOperNodeIdChangeNotif notifications from being generated by this system.")
_CtsxSxpBindingConflictNotifEnable_Type = TruthValue
_CtsxSxpBindingConflictNotifEnable_Object = MibScalar
ctsxSxpBindingConflictNotifEnable = _CtsxSxpBindingConflictNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 4, 9),
    _CtsxSxpBindingConflictNotifEnable_Type()
)
ctsxSxpBindingConflictNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsxSxpBindingConflictNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpBindingConflictNotifEnable.setDescription("This object specifies whether the system generates the ctsxSxpBindingConflictNotif. A value of 'false' will prevent ctsxSxpBindingConflictNotif notifications from being generated by this system.")
_CiscoTrustSecSxpMIBNotifsOnlyInfo_ObjectIdentity = ObjectIdentity
ciscoTrustSecSxpMIBNotifsOnlyInfo = _CiscoTrustSecSxpMIBNotifsOnlyInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5)
)
_CtsxSgtMapExpansionVrf_Type = CiscoVrfName
_CtsxSgtMapExpansionVrf_Object = MibScalar
ctsxSgtMapExpansionVrf = _CtsxSgtMapExpansionVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 1),
    _CtsxSgtMapExpansionVrf_Type()
)
ctsxSgtMapExpansionVrf.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionVrf.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionVrf.setDescription("This object indicates the VRF name for which host SGT bindings cannot be expanded.")
_CtsxSgtMapExpansionAddrType_Type = InetAddressType
_CtsxSgtMapExpansionAddrType_Object = MibScalar
ctsxSgtMapExpansionAddrType = _CtsxSgtMapExpansionAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 2),
    _CtsxSgtMapExpansionAddrType_Type()
)
ctsxSgtMapExpansionAddrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionAddrType.setDescription("This object indicates the type of subnet address for which host SGT binding cannot be expanded.")
_CtsxSgtMapExpansionAddr_Type = InetAddress
_CtsxSgtMapExpansionAddr_Object = MibScalar
ctsxSgtMapExpansionAddr = _CtsxSgtMapExpansionAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 3),
    _CtsxSgtMapExpansionAddr_Type()
)
ctsxSgtMapExpansionAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionAddr.setDescription("This object indicates the subnet address for which host SGT binding cannot be expanded. The type of this address is determined by the value of ctsxSgtMapExpansionAddrType object.")
_CtsxSgtMapExpansionAddrPrefixLength_Type = InetAddressPrefixLength
_CtsxSgtMapExpansionAddrPrefixLength_Object = MibScalar
ctsxSgtMapExpansionAddrPrefixLength = _CtsxSgtMapExpansionAddrPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 4),
    _CtsxSgtMapExpansionAddrPrefixLength_Type()
)
ctsxSgtMapExpansionAddrPrefixLength.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionAddrPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapExpansionAddrPrefixLength.setDescription("This object indicates the length of the prefix associated with ctsxSgtMapExpansionAddr. This object is always interpreted with the value of ctsxSgtMapExpansionAddrType object.")
_CtsxSxpNotifErrMsg_Type = SnmpAdminString
_CtsxSxpNotifErrMsg_Object = MibScalar
ctsxSxpNotifErrMsg = _CtsxSxpNotifErrMsg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 5),
    _CtsxSxpNotifErrMsg_Type()
)
ctsxSxpNotifErrMsg.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSxpNotifErrMsg.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpNotifErrMsg.setDescription("This object indicates error message associated with notifications.")
_CtsxSgtMapConflictingVrfName_Type = CiscoVrfName
_CtsxSgtMapConflictingVrfName_Object = MibScalar
ctsxSgtMapConflictingVrfName = _CtsxSgtMapConflictingVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 6),
    _CtsxSgtMapConflictingVrfName_Type()
)
ctsxSgtMapConflictingVrfName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingVrfName.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingVrfName.setDescription("This object indicates the VRF name of the SXP connection on which conflicting SGT mapping was received.")
_CtsxSgtMapConflictingAddrType_Type = InetAddressType
_CtsxSgtMapConflictingAddrType_Object = MibScalar
ctsxSgtMapConflictingAddrType = _CtsxSgtMapConflictingAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 7),
    _CtsxSgtMapConflictingAddrType_Type()
)
ctsxSgtMapConflictingAddrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingAddrType.setDescription("This object indicates the type of Internet address in the conflicting SGT mapping.")
_CtsxSgtMapConflictingAddr_Type = InetAddress
_CtsxSgtMapConflictingAddr_Object = MibScalar
ctsxSgtMapConflictingAddr = _CtsxSgtMapConflictingAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 8),
    _CtsxSgtMapConflictingAddr_Type()
)
ctsxSgtMapConflictingAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingAddr.setDescription("This object indicates the Internet address in the conflicting SGT mapping. The type of this address is determined by the value of ctsxSgtMapConflictingAddrType object.")
_CtsxSgtMapConflictingOldSgt_Type = CtsSecurityGroupTag
_CtsxSgtMapConflictingOldSgt_Object = MibScalar
ctsxSgtMapConflictingOldSgt = _CtsxSgtMapConflictingOldSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 9),
    _CtsxSgtMapConflictingOldSgt_Type()
)
ctsxSgtMapConflictingOldSgt.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingOldSgt.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingOldSgt.setDescription("The existing value of Security Group Tag (SGT) in SGT mapping for which conflict has occurred.")
_CtsxSgtMapConflictingNewSgt_Type = CtsSecurityGroupTag
_CtsxSgtMapConflictingNewSgt_Object = MibScalar
ctsxSgtMapConflictingNewSgt = _CtsxSgtMapConflictingNewSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 10),
    _CtsxSgtMapConflictingNewSgt_Type()
)
ctsxSgtMapConflictingNewSgt.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingNewSgt.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapConflictingNewSgt.setDescription("The new value of Security Group Tag (SGT) in SGT mapping that conflicts with the existing SGT.")
_CtsxSxpOldOperNodeId_Type = Unsigned32
_CtsxSxpOldOperNodeId_Object = MibScalar
ctsxSxpOldOperNodeId = _CtsxSxpOldOperNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 1, 5, 11),
    _CtsxSxpOldOperNodeId_Type()
)
ctsxSxpOldOperNodeId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsxSxpOldOperNodeId.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpOldOperNodeId.setDescription("The SXP node ID that was in use by this SXP node and now replaced by a new SXP node ID represented by ctsxSxpOperNodeId.")
_CiscoTrustSecSxpMIBConform_ObjectIdentity = ObjectIdentity
ciscoTrustSecSxpMIBConform = _CiscoTrustSecSxpMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2)
)
_CiscoTrustSecSxpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTrustSecSxpMIBCompliances = _CiscoTrustSecSxpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 1)
)
_CiscoTrustSecSxpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTrustSecSxpMIBGroups = _CiscoTrustSecSxpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2)
)

# Managed Objects groups

ctsxSxpGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 1)
)
ctsxSxpGlobalGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpEnable"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConfigDefaultPasswordType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConfigDefaultPassword"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpViewDefaultPasswordType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpViewDefaultPassword"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpDefaultSourceAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpDefaultSourceAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpRetryPeriod"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpReconPeriod"))
)
if mibBuilder.loadTexts:
    ctsxSxpGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpGlobalGroup.setDescription("A collection of objects providing management functionality of global SXP configuration.")

ctsxSxpConnectionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 2)
)
ctsxSxpConnectionGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnSourceAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnSourceAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnPasswordUsed"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnConfigPasswordType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnConfigPassword"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnViewPasswordType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnViewPassword"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnModeLocation"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnMode"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnInstance"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnStatusLastChange"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnStatus"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpVrfId"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnStorageType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnRowStatus"))
)
if mibBuilder.loadTexts:
    ctsxSxpConnectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnectionGroup.setDescription("A collection of objects providing management functionality of SXP connections.")

ctsxIpSgtMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 3)
)
ctsxIpSgtMappingGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingSgt"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingInstance"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingVrfName"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingStatus"))
)
if mibBuilder.loadTexts:
    ctsxIpSgtMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxIpSgtMappingGroup.setDescription("A collection of objects providing management functionality of SGT mapping for SXP.")

ctsxSxpVersionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 4)
)
ctsxSxpVersionGroup.setObjects(
    ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnVersion")
)
if mibBuilder.loadTexts:
    ctsxSxpVersionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpVersionGroup.setDescription("A collection of object(s) providing version information for SXP.")

ctsxSxpBindingLogGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 5)
)
ctsxSxpBindingLogGroup.setObjects(
    ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpBindingChangesLogEnable")
)
if mibBuilder.loadTexts:
    ctsxSxpBindingLogGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpBindingLogGroup.setDescription("A collection of object(s) providing logging control for SXP binding.")

ctsxSxpBindingNotifInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 6)
)
ctsxSxpBindingNotifInfoGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionVrf"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionAddrPrefixLength"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingVrfName"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingOldSgt"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingNewSgt"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpOldOperNodeId"))
)
if mibBuilder.loadTexts:
    ctsxSxpBindingNotifInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpBindingNotifInfoGroup.setDescription("A collection of object(s) providing variable binding information for SXP notifications.")

ctsxSxpNotifErrMsgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 7)
)
ctsxSxpNotifErrMsgGroup.setObjects(
    ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNotifErrMsg")
)
if mibBuilder.loadTexts:
    ctsxSxpNotifErrMsgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpNotifErrMsgGroup.setDescription("A collection of object(s) providing detailed error messages for SXP notifications.")

ctsxSxpNodeIdInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 8)
)
ctsxSxpNodeIdInfoGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpAdminNodeId"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNodeIdInterface"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNodeIdIpAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNodeIdIpAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpOperNodeId"))
)
if mibBuilder.loadTexts:
    ctsxSxpNodeIdInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpNodeIdInfoGroup.setDescription("A collection of object(s) providing SXP node ID information for the system.")

ctsxSxpSgtMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 9)
)
ctsxSxpSgtMapGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapSgt"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapInstance"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapVrfName"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapStatus"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionLimit"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionCount"))
)
if mibBuilder.loadTexts:
    ctsxSxpSgtMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpSgtMapGroup.setDescription("A collection of objects providing management functionality of SGT mapping and expansion for SXP.")

ctsxNotifsControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 10)
)
ctsxNotifsControlGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnSourceAddrErrNotifEnable"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpMsgParseErrNotifEnable"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnConfigErrNotifEnable"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpBindingErrNotifEnable"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnUpNotifEnable"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnDownNotifEnable"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpExpansionFailNotifEnable"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpOperNodeIdChangeNotifEnable"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpBindingConflictNotifEnable"))
)
if mibBuilder.loadTexts:
    ctsxNotifsControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxNotifsControlGroup.setDescription("A collection of objects providing notification control for SXP.")

ctsxSxpGlobalHoldTimeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 12)
)
ctsxSxpGlobalHoldTimeGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSpeakerMinHoldTime"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpListenerMinHoldTime"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpListenerMaxHoldTime"))
)
if mibBuilder.loadTexts:
    ctsxSxpGlobalHoldTimeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpGlobalHoldTimeGroup.setDescription("A collection of objects providing global hold-time information for SXP connections.")

ctsxSxpConnHoldTimeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 13)
)
ctsxSxpConnHoldTimeGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnSpeakerMinHoldTime"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnListenerMinHoldTime"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnListenerMaxHoldTime"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnHoldTime"))
)
if mibBuilder.loadTexts:
    ctsxSxpConnHoldTimeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnHoldTimeGroup.setDescription("A collection of objects providing hold-time information for each SXP connection.")

ctsxSxpConnCapbilityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 14)
)
ctsxSxpConnCapbilityGroup.setObjects(
    ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnCapability")
)
if mibBuilder.loadTexts:
    ctsxSxpConnCapbilityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpConnCapbilityGroup.setDescription("A collection of object(s) providing capability information for each SXP connection.")

ctsxSxpVersionSupportGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 15)
)
ctsxSxpVersionSupportGroup.setObjects(
    ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpVersionSupport")
)
if mibBuilder.loadTexts:
    ctsxSxpVersionSupportGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSxpVersionSupportGroup.setDescription("A collection of object(s) providing SXP version capability information.")

ctsxSgtMapPeerSeqGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 16)
)
ctsxSgtMapPeerSeqGroup.setObjects(
    ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapPeerSeq")
)
if mibBuilder.loadTexts:
    ctsxSgtMapPeerSeqGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxSgtMapPeerSeqGroup.setDescription("A collection of object(s) providing Peer Sequence information.")

ctsxBiDirectionalSxpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 17)
)
ctsxBiDirectionalSxpGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnBiDirListenerStatus"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnBiDirListenerHoldTime"))
)
if mibBuilder.loadTexts:
    ctsxBiDirectionalSxpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsxBiDirectionalSxpGroup.setDescription("A collection of object(s) providing Bi-directional SXP information.")


# Notification objects

ctsxSxpConnSourceAddrErrNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0, 1)
)
ctsxSxpConnSourceAddrErrNotif.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddr"))
)
if mibBuilder.loadTexts:
    ctsxSxpConnSourceAddrErrNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxSxpConnSourceAddrErrNotif.setDescription("A ctsxSxpConnSourceAddrErrNotif is generated if the system is not able to establish SXP connection using ctsxSxpConnOperSourceAddr.")

ctsxSxpMsgParseErrNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0, 2)
)
ctsxSxpMsgParseErrNotif.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNotifErrMsg"))
)
if mibBuilder.loadTexts:
    ctsxSxpMsgParseErrNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxSxpMsgParseErrNotif.setDescription("A ctsxSxpMsgParseErrNotif is generated if the system is not able to parse a received SXP message.")

ctsxSxpConnConfigErrNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0, 3)
)
ctsxSxpConnConfigErrNotif.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNotifErrMsg"))
)
if mibBuilder.loadTexts:
    ctsxSxpConnConfigErrNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxSxpConnConfigErrNotif.setDescription("A ctsxSxpConnConfigErrNotif is generated if the system detects a configuration error for an SXP connection.")

ctsxSxpBindingErrNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0, 4)
)
ctsxSxpBindingErrNotif.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapSgt"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapInstance"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapVrfName"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNotifErrMsg"))
)
if mibBuilder.loadTexts:
    ctsxSxpBindingErrNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxSxpBindingErrNotif.setDescription("A ctsxSxpBindingErrNotif is generated if the address in the SGT mapping is not found in routing and forwarding table of the system.")

ctsxSxpConnUpNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0, 5)
)
ctsxSxpConnUpNotif.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnInstance"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnStatus"))
)
if mibBuilder.loadTexts:
    ctsxSxpConnUpNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxSxpConnUpNotif.setDescription("A ctsxSxpConnUpNotif is generated if the ctsxSxpConnStatus for an SXP connection transitioned into 'on' state.")

ctsxSxpConnDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0, 6)
)
ctsxSxpConnDownNotif.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnOperSourceAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnInstance"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnStatus"))
)
if mibBuilder.loadTexts:
    ctsxSxpConnDownNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxSxpConnDownNotif.setDescription("A ctsxSxpConnDownNotif is generated if ctsxSxpConnStatus for an SXP connection left the 'on' state and transitioned into some other state.")

ctsxSxpExpansionFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0, 7)
)
ctsxSxpExpansionFailNotif.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionLimit"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionCount"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionVrf"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapExpansionAddrPrefixLength"))
)
if mibBuilder.loadTexts:
    ctsxSxpExpansionFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxSxpExpansionFailNotif.setDescription("A ctsxSxpExpansionFailNotif is generated if the number of expanded SGT maps reaches the configured limit and the received SGT mapping can not be expanded.")

ctsxSxpOperNodeIdChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0, 8)
)
ctsxSxpOperNodeIdChangeNotif.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpOldOperNodeId"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpOperNodeId"))
)
if mibBuilder.loadTexts:
    ctsxSxpOperNodeIdChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxSxpOperNodeIdChangeNotif.setDescription("A ctsxSxpOperNodeIdChangeNotif is generated if the value of ctsxSxpOperNodeId changes.")

ctsxSxpBindingConflictNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 0, 9)
)
ctsxSxpBindingConflictNotif.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingVrfName"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingAddrType"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingAddr"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingOldSgt"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapConflictingNewSgt"))
)
if mibBuilder.loadTexts:
    ctsxSxpBindingConflictNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxSxpBindingConflictNotif.setDescription("A ctsxSxpBindingConflictNotif is generated if the device receives conflicting SGT mapping information.")


# Notifications groups

ctsxNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 2, 11)
)
ctsxNotifsGroup.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnSourceAddrErrNotif"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpMsgParseErrNotif"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnConfigErrNotif"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpBindingErrNotif"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnUpNotif"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnDownNotif"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpExpansionFailNotif"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpOperNodeIdChangeNotif"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpBindingConflictNotif"))
)
if mibBuilder.loadTexts:
    ctsxNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsxNotifsGroup.setDescription("A collection of notifications for SXP.")


# Agent capabilities


# Module compliance

ciscoTrustSecSxpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 1, 1)
)
ciscoTrustSecSxpMIBCompliance.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpGlobalGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnectionGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIBCompliance.setDescription("The compliance statement for the CISCO-TRUSTSEC-SXP-MIB.")

ciscoTrustSecSxpMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 1, 2)
)
ciscoTrustSecSxpMIBCompliance2.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpGlobalGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnectionGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpVersionGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIBCompliance2.setDescription("The compliance statement for the CISCO-TRUSTSEC-SXP-MIB.")

ciscoTrustSecSxpMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 1, 3)
)
ciscoTrustSecSxpMIBCompliance3.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpGlobalGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnectionGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpVersionGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpBindingLogGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpBindingNotifInfoGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNodeIdInfoGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxNotifsControlGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxNotifsGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNotifErrMsgGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpGlobalHoldTimeGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnHoldTimeGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnCapbilityGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpVersionSupportGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapPeerSeqGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIBCompliance3.setDescription("The compliance statement for the CISCO-TRUSTSEC-SXP-MIB.")

ciscoTrustSecSxpMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 720, 2, 1, 4)
)
ciscoTrustSecSxpMIBCompliance4.setObjects(
      *(("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpGlobalGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnectionGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpVersionGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpBindingLogGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpBindingNotifInfoGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNodeIdInfoGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxIpSgtMappingGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpSgtMapGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxNotifsControlGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxNotifsGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpNotifErrMsgGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpGlobalHoldTimeGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnHoldTimeGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpConnCapbilityGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSxpVersionSupportGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxSgtMapPeerSeqGroup"),
        ("CISCO-TRUSTSEC-SXP-MIB", "ctsxBiDirectionalSxpGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIBCompliance4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpMIBCompliance4.setDescription("The compliance statement for the CISCO-TRUSTSEC-SXP-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TRUSTSEC-SXP-MIB",
    **{"ciscoTrustSecSxpMIB": ciscoTrustSecSxpMIB,
       "ciscoTrustSecSxpMIBNotifs": ciscoTrustSecSxpMIBNotifs,
       "ctsxSxpConnSourceAddrErrNotif": ctsxSxpConnSourceAddrErrNotif,
       "ctsxSxpMsgParseErrNotif": ctsxSxpMsgParseErrNotif,
       "ctsxSxpConnConfigErrNotif": ctsxSxpConnConfigErrNotif,
       "ctsxSxpBindingErrNotif": ctsxSxpBindingErrNotif,
       "ctsxSxpConnUpNotif": ctsxSxpConnUpNotif,
       "ctsxSxpConnDownNotif": ctsxSxpConnDownNotif,
       "ctsxSxpExpansionFailNotif": ctsxSxpExpansionFailNotif,
       "ctsxSxpOperNodeIdChangeNotif": ctsxSxpOperNodeIdChangeNotif,
       "ctsxSxpBindingConflictNotif": ctsxSxpBindingConflictNotif,
       "ciscoTrustSecSxpMIBObjects": ciscoTrustSecSxpMIBObjects,
       "ctsxSxpGlobalObjects": ctsxSxpGlobalObjects,
       "ctsxSxpEnable": ctsxSxpEnable,
       "ctsxSxpConfigDefaultPasswordType": ctsxSxpConfigDefaultPasswordType,
       "ctsxSxpConfigDefaultPassword": ctsxSxpConfigDefaultPassword,
       "ctsxSxpViewDefaultPasswordType": ctsxSxpViewDefaultPasswordType,
       "ctsxSxpViewDefaultPassword": ctsxSxpViewDefaultPassword,
       "ctsxSxpDefaultSourceAddrType": ctsxSxpDefaultSourceAddrType,
       "ctsxSxpDefaultSourceAddr": ctsxSxpDefaultSourceAddr,
       "ctsxSxpRetryPeriod": ctsxSxpRetryPeriod,
       "ctsxSxpReconPeriod": ctsxSxpReconPeriod,
       "ctsxSxpBindingChangesLogEnable": ctsxSxpBindingChangesLogEnable,
       "ctsxSgtMapExpansionLimit": ctsxSgtMapExpansionLimit,
       "ctsxSgtMapExpansionCount": ctsxSgtMapExpansionCount,
       "ctsxSxpAdminNodeId": ctsxSxpAdminNodeId,
       "ctsxSxpNodeIdInterface": ctsxSxpNodeIdInterface,
       "ctsxSxpNodeIdIpAddrType": ctsxSxpNodeIdIpAddrType,
       "ctsxSxpNodeIdIpAddr": ctsxSxpNodeIdIpAddr,
       "ctsxSxpOperNodeId": ctsxSxpOperNodeId,
       "ctsxSxpSpeakerMinHoldTime": ctsxSxpSpeakerMinHoldTime,
       "ctsxSxpListenerMinHoldTime": ctsxSxpListenerMinHoldTime,
       "ctsxSxpListenerMaxHoldTime": ctsxSxpListenerMaxHoldTime,
       "ctsxSxpVersionSupport": ctsxSxpVersionSupport,
       "ctsxSxpConnectionObjects": ctsxSxpConnectionObjects,
       "ctsxSxpConnectionTable": ctsxSxpConnectionTable,
       "ctsxSxpConnectionEntry": ctsxSxpConnectionEntry,
       "ctsxSxpConnVrfName": ctsxSxpConnVrfName,
       "ctsxSxpConnPeerAddrType": ctsxSxpConnPeerAddrType,
       "ctsxSxpConnPeerAddr": ctsxSxpConnPeerAddr,
       "ctsxSxpConnSourceAddrType": ctsxSxpConnSourceAddrType,
       "ctsxSxpConnSourceAddr": ctsxSxpConnSourceAddr,
       "ctsxSxpConnOperSourceAddrType": ctsxSxpConnOperSourceAddrType,
       "ctsxSxpConnOperSourceAddr": ctsxSxpConnOperSourceAddr,
       "ctsxSxpConnPasswordUsed": ctsxSxpConnPasswordUsed,
       "ctsxSxpConnConfigPasswordType": ctsxSxpConnConfigPasswordType,
       "ctsxSxpConnConfigPassword": ctsxSxpConnConfigPassword,
       "ctsxSxpConnViewPasswordType": ctsxSxpConnViewPasswordType,
       "ctsxSxpConnViewPassword": ctsxSxpConnViewPassword,
       "ctsxSxpConnModeLocation": ctsxSxpConnModeLocation,
       "ctsxSxpConnMode": ctsxSxpConnMode,
       "ctsxSxpConnInstance": ctsxSxpConnInstance,
       "ctsxSxpConnStatusLastChange": ctsxSxpConnStatusLastChange,
       "ctsxSxpConnStatus": ctsxSxpConnStatus,
       "ctsxSxpVrfId": ctsxSxpVrfId,
       "ctsxSxpConnStorageType": ctsxSxpConnStorageType,
       "ctsxSxpConnRowStatus": ctsxSxpConnRowStatus,
       "ctsxSxpConnVersion": ctsxSxpConnVersion,
       "ctsxSxpConnSpeakerMinHoldTime": ctsxSxpConnSpeakerMinHoldTime,
       "ctsxSxpConnListenerMinHoldTime": ctsxSxpConnListenerMinHoldTime,
       "ctsxSxpConnListenerMaxHoldTime": ctsxSxpConnListenerMaxHoldTime,
       "ctsxSxpConnHoldTime": ctsxSxpConnHoldTime,
       "ctsxSxpConnCapability": ctsxSxpConnCapability,
       "ctsxSxpConnBiDirListenerStatus": ctsxSxpConnBiDirListenerStatus,
       "ctsxSxpConnBiDirListenerHoldTime": ctsxSxpConnBiDirListenerHoldTime,
       "ctsxSxpSgtObjects": ctsxSxpSgtObjects,
       "ctsxIpSgtMappingTable": ctsxIpSgtMappingTable,
       "ctsxIpSgtMappingEntry": ctsxIpSgtMappingEntry,
       "ctsxIpSgtMappingVrfId": ctsxIpSgtMappingVrfId,
       "ctsxIpSgtMappingAddrType": ctsxIpSgtMappingAddrType,
       "ctsxIpSgtMappingAddr": ctsxIpSgtMappingAddr,
       "ctsxIpSgtMappingPeerAddrType": ctsxIpSgtMappingPeerAddrType,
       "ctsxIpSgtMappingPeerAddr": ctsxIpSgtMappingPeerAddr,
       "ctsxIpSgtMappingSgt": ctsxIpSgtMappingSgt,
       "ctsxIpSgtMappingInstance": ctsxIpSgtMappingInstance,
       "ctsxIpSgtMappingVrfName": ctsxIpSgtMappingVrfName,
       "ctsxIpSgtMappingStatus": ctsxIpSgtMappingStatus,
       "ctsxSxpSgtMapTable": ctsxSxpSgtMapTable,
       "ctsxSxpSgtMapEntry": ctsxSxpSgtMapEntry,
       "ctsxSxpSgtMapVrfId": ctsxSxpSgtMapVrfId,
       "ctsxSxpSgtMapAddrType": ctsxSxpSgtMapAddrType,
       "ctsxSxpSgtMapAddr": ctsxSxpSgtMapAddr,
       "ctsxSxpSgtMapAddrPrefixLength": ctsxSxpSgtMapAddrPrefixLength,
       "ctsxSxpSgtMapPeerAddrType": ctsxSxpSgtMapPeerAddrType,
       "ctsxSxpSgtMapPeerAddr": ctsxSxpSgtMapPeerAddr,
       "ctsxSxpSgtMapSgt": ctsxSxpSgtMapSgt,
       "ctsxSxpSgtMapInstance": ctsxSxpSgtMapInstance,
       "ctsxSxpSgtMapVrfName": ctsxSxpSgtMapVrfName,
       "ctsxSxpSgtMapPeerSeq": ctsxSxpSgtMapPeerSeq,
       "ctsxSxpSgtMapStatus": ctsxSxpSgtMapStatus,
       "ciscoTrustSecSxpMIBNotifsControl": ciscoTrustSecSxpMIBNotifsControl,
       "ctsxSxpConnSourceAddrErrNotifEnable": ctsxSxpConnSourceAddrErrNotifEnable,
       "ctsxSxpMsgParseErrNotifEnable": ctsxSxpMsgParseErrNotifEnable,
       "ctsxSxpConnConfigErrNotifEnable": ctsxSxpConnConfigErrNotifEnable,
       "ctsxSxpBindingErrNotifEnable": ctsxSxpBindingErrNotifEnable,
       "ctsxSxpConnUpNotifEnable": ctsxSxpConnUpNotifEnable,
       "ctsxSxpConnDownNotifEnable": ctsxSxpConnDownNotifEnable,
       "ctsxSxpExpansionFailNotifEnable": ctsxSxpExpansionFailNotifEnable,
       "ctsxSxpOperNodeIdChangeNotifEnable": ctsxSxpOperNodeIdChangeNotifEnable,
       "ctsxSxpBindingConflictNotifEnable": ctsxSxpBindingConflictNotifEnable,
       "ciscoTrustSecSxpMIBNotifsOnlyInfo": ciscoTrustSecSxpMIBNotifsOnlyInfo,
       "ctsxSgtMapExpansionVrf": ctsxSgtMapExpansionVrf,
       "ctsxSgtMapExpansionAddrType": ctsxSgtMapExpansionAddrType,
       "ctsxSgtMapExpansionAddr": ctsxSgtMapExpansionAddr,
       "ctsxSgtMapExpansionAddrPrefixLength": ctsxSgtMapExpansionAddrPrefixLength,
       "ctsxSxpNotifErrMsg": ctsxSxpNotifErrMsg,
       "ctsxSgtMapConflictingVrfName": ctsxSgtMapConflictingVrfName,
       "ctsxSgtMapConflictingAddrType": ctsxSgtMapConflictingAddrType,
       "ctsxSgtMapConflictingAddr": ctsxSgtMapConflictingAddr,
       "ctsxSgtMapConflictingOldSgt": ctsxSgtMapConflictingOldSgt,
       "ctsxSgtMapConflictingNewSgt": ctsxSgtMapConflictingNewSgt,
       "ctsxSxpOldOperNodeId": ctsxSxpOldOperNodeId,
       "ciscoTrustSecSxpMIBConform": ciscoTrustSecSxpMIBConform,
       "ciscoTrustSecSxpMIBCompliances": ciscoTrustSecSxpMIBCompliances,
       "ciscoTrustSecSxpMIBCompliance": ciscoTrustSecSxpMIBCompliance,
       "ciscoTrustSecSxpMIBCompliance2": ciscoTrustSecSxpMIBCompliance2,
       "ciscoTrustSecSxpMIBCompliance3": ciscoTrustSecSxpMIBCompliance3,
       "ciscoTrustSecSxpMIBCompliance4": ciscoTrustSecSxpMIBCompliance4,
       "ciscoTrustSecSxpMIBGroups": ciscoTrustSecSxpMIBGroups,
       "ctsxSxpGlobalGroup": ctsxSxpGlobalGroup,
       "ctsxSxpConnectionGroup": ctsxSxpConnectionGroup,
       "ctsxIpSgtMappingGroup": ctsxIpSgtMappingGroup,
       "ctsxSxpVersionGroup": ctsxSxpVersionGroup,
       "ctsxSxpBindingLogGroup": ctsxSxpBindingLogGroup,
       "ctsxSxpBindingNotifInfoGroup": ctsxSxpBindingNotifInfoGroup,
       "ctsxSxpNotifErrMsgGroup": ctsxSxpNotifErrMsgGroup,
       "ctsxSxpNodeIdInfoGroup": ctsxSxpNodeIdInfoGroup,
       "ctsxSxpSgtMapGroup": ctsxSxpSgtMapGroup,
       "ctsxNotifsControlGroup": ctsxNotifsControlGroup,
       "ctsxNotifsGroup": ctsxNotifsGroup,
       "ctsxSxpGlobalHoldTimeGroup": ctsxSxpGlobalHoldTimeGroup,
       "ctsxSxpConnHoldTimeGroup": ctsxSxpConnHoldTimeGroup,
       "ctsxSxpConnCapbilityGroup": ctsxSxpConnCapbilityGroup,
       "ctsxSxpVersionSupportGroup": ctsxSxpVersionSupportGroup,
       "ctsxSgtMapPeerSeqGroup": ctsxSgtMapPeerSeqGroup,
       "ctsxBiDirectionalSxpGroup": ctsxBiDirectionalSxpGroup}
)
