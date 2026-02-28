# SNMP MIB module (CISCO-CRYPTO-ACCELERATOR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CRYPTO-ACCELERATOR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:14 2026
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

(ModuleOperType,) = mibBuilder.importSymbols(
    "CISCO-ENTITY-FRU-CONTROL-MIB",
    "ModuleOperType")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCryptoAcceleratorMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467)
)
if mibBuilder.loadTexts:
    ciscoCryptoAcceleratorMIB.setRevisions(
        ("2005-03-08 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCryptoAcceleratorMIB.setLastUpdated("200503080000Z")
if mibBuilder.loadTexts:
    ciscoCryptoAcceleratorMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCryptoAcceleratorMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ipsecurity@cisco.com ")
if mibBuilder.loadTexts:
    ciscoCryptoAcceleratorMIB.setDescription("The MIB module for monitoring the identity, status, activity and faults of crypto accelerator (CA) modules used in devices implementing security services. The purpose of this MIB is to facilitate the following: 1) facilitate the discovery of hardware crypto accelerator modules installed in a security device 2) monitor the activity, faults and performance of hardware crypto accelerators and help the Network Management Station (NMS) correlate the performance of the CA modules with that of the security services (IPsec, SSL, SSH, PKI etc) using the modules. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CAModuleType(TextualConvention, Integer32):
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
              19)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("software", 2),
          ("integrated", 3),
          ("sep", 4),
          ("sepe", 5),
          ("a1700VpnModule", 6),
          ("aimVpnIBp", 7),
          ("aimVpnIEp", 8),
          ("aimVpnIIBp", 9),
          ("aimVpnIIEp", 10),
          ("aimVpnIIHp", 11),
          ("isa", 12),
          ("vam", 13),
          ("vam2", 14),
          ("vam2plus", 15),
          ("vpnsm", 16),
          ("caviumNitrox", 17),
          ("caviumNitroxII", 18),
          ("caviumNitroxLite", 19))
    )

    if mibBuilder.loadTexts:
        description = " This type yields the marketing label of the module type and supplements the corresponding entPhysicalVendorType MIB variable, if the crypto accelerator has an entry in entPhysicalTable. The value 'other' has been provided to keep the MIB still applicable while new crypto accelerators emerge. 'software' denotes the software implementation of crypto functions. 'integrated' denotes crypto accelerator modules which are integrated into the managed entity and are hence not modular. 'sep' and 'sepe' are scalable encryption processors used in VPN3000 series concentrators. 'a1700VpnModule' identifies the crypto accelerator used in in 1700 series routers. 'aimVpn' series of crypto accelerators are designed specifically for 2600 and 3700 platforms. Further, the aimVpnII series also function on 2800 series routers. 'aimVpn' series of crypto accelerators are designed specifically for 2600 and 2700 platforms. 'isa' is designed for 7200 series routers. 'vam' series of crypto accelerators are to be used on 7200 and 7300 series routers. 'vpnsm' denotes the Catalyst 6500 VPN service module, which is deemed a sophisticated 'crypto accelerator'. The 'caviumNitrox' series of crypto accelerators represent the crypto accelerator chipsets used in ASA devices. "


class CAModuleCount(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This type denotes the count of crypto accelerators."


class CAProtocolType(TextualConvention, Integer32):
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
              7)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("ikev1", 2),
          ("ikev2", 3),
          ("ipsec", 4),
          ("ssl", 5),
          ("ssh", 6),
          ("srtp", 7))
    )

    if mibBuilder.loadTexts:
        description = "The security protocol using the services of the crypto accelerator module. The list of protocols supported commonly by crypto accelerators include Internet Key Exchange (ike), IP Security Phase-2 protocols (ipsec), Secure Shell (ssh), Secure Socket Layer (ssl) and Secure Real-time Transport Protocol (srtp). The value 'other' has been provided so that the MIB may still be valid while new protocols emerge and the MIB has not been updated to enumerate them."


# MIB Managed Objects in the order of their OIDs

_CiscoCryAcceleratorMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCryAcceleratorMIBNotifs = _CiscoCryAcceleratorMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 0)
)
_CiscoCryAcceleratorMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCryAcceleratorMIBObjects = _CiscoCryAcceleratorMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1)
)
_CcaCapability_ObjectIdentity = ObjectIdentity
ccaCapability = _CcaCapability_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 1)
)
_CcaSupportsHwCrypto_Type = TruthValue
_CcaSupportsHwCrypto_Object = MibScalar
ccaSupportsHwCrypto = _CcaSupportsHwCrypto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 1, 1),
    _CcaSupportsHwCrypto_Type()
)
ccaSupportsHwCrypto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaSupportsHwCrypto.setStatus("current")
if mibBuilder.loadTexts:
    ccaSupportsHwCrypto.setDescription("This MIB object assumes the value of True if the managed device is capable of including hardware crypto accelerator. ")
_CcaSupportsModularHwCrypto_Type = TruthValue
_CcaSupportsModularHwCrypto_Object = MibScalar
ccaSupportsModularHwCrypto = _CcaSupportsModularHwCrypto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 1, 2),
    _CcaSupportsModularHwCrypto_Type()
)
ccaSupportsModularHwCrypto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaSupportsModularHwCrypto.setStatus("current")
if mibBuilder.loadTexts:
    ccaSupportsModularHwCrypto.setDescription("This MIB object assumes the value of True if the managed device supports field removable hardware crypto accelerators. ")


class _CcaMaxAccelerators_Type(Integer32):
    """Custom type ccaMaxAccelerators based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 50),
    )


_CcaMaxAccelerators_Type.__name__ = "Integer32"
_CcaMaxAccelerators_Object = MibScalar
ccaMaxAccelerators = _CcaMaxAccelerators_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 1, 3),
    _CcaMaxAccelerators_Type()
)
ccaMaxAccelerators.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaMaxAccelerators.setStatus("current")
if mibBuilder.loadTexts:
    ccaMaxAccelerators.setDescription("The maximum number of hardware crypto accelerators which may be simultaneously operational in this device. If the managed device can support only software encryption, the value of this MIB object should be set to zero. If there is not set limit on the maximum number of crypto accelerator modules which the managed device can support, the agent should return a value of '-1' for this MIB variable. ")
_CcaMaxCryptoThroughput_Type = Unsigned32
_CcaMaxCryptoThroughput_Object = MibScalar
ccaMaxCryptoThroughput = _CcaMaxCryptoThroughput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 1, 4),
    _CcaMaxCryptoThroughput_Type()
)
ccaMaxCryptoThroughput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaMaxCryptoThroughput.setStatus("current")
if mibBuilder.loadTexts:
    ccaMaxCryptoThroughput.setUnits("megabits per second")
if mibBuilder.loadTexts:
    ccaMaxCryptoThroughput.setDescription("The maximum crypto throughput that may be supported by the managed device with the current number of active crypto accelerators. If this value cannot be determined, the agent should return a value of 0. ")
_CcaMaxCryptoConnections_Type = Unsigned32
_CcaMaxCryptoConnections_Object = MibScalar
ccaMaxCryptoConnections = _CcaMaxCryptoConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 1, 5),
    _CcaMaxCryptoConnections_Type()
)
ccaMaxCryptoConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaMaxCryptoConnections.setStatus("current")
if mibBuilder.loadTexts:
    ccaMaxCryptoConnections.setDescription("The maximum number of VPN flows (connections) the managed device can support with the current number of active crypto accelerators. If this value cannot be determined, the agent should return a value of 0. ")
_CcaActivity_ObjectIdentity = ObjectIdentity
ccaActivity = _CcaActivity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2)
)
_CcaGlobalStats_ObjectIdentity = ObjectIdentity
ccaGlobalStats = _CcaGlobalStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 1)
)
_CcaGlobalNumActiveAccelerators_Type = CAModuleCount
_CcaGlobalNumActiveAccelerators_Object = MibScalar
ccaGlobalNumActiveAccelerators = _CcaGlobalNumActiveAccelerators_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 1, 1),
    _CcaGlobalNumActiveAccelerators_Type()
)
ccaGlobalNumActiveAccelerators.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaGlobalNumActiveAccelerators.setStatus("current")
if mibBuilder.loadTexts:
    ccaGlobalNumActiveAccelerators.setDescription("The number of crypto accelerators which are in state 'active'.")
_CcaGlobalNumNonOperAccelerators_Type = CAModuleCount
_CcaGlobalNumNonOperAccelerators_Object = MibScalar
ccaGlobalNumNonOperAccelerators = _CcaGlobalNumNonOperAccelerators_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 1, 2),
    _CcaGlobalNumNonOperAccelerators_Type()
)
ccaGlobalNumNonOperAccelerators.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaGlobalNumNonOperAccelerators.setStatus("current")
if mibBuilder.loadTexts:
    ccaGlobalNumNonOperAccelerators.setDescription("The number of crypto accelerators which are in a state other than 'active'. ")
_CcaGlobalInOctets_Type = Counter64
_CcaGlobalInOctets_Object = MibScalar
ccaGlobalInOctets = _CcaGlobalInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 1, 3),
    _CcaGlobalInOctets_Type()
)
ccaGlobalInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaGlobalInOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaGlobalInOctets.setDescription("The total number of octets input to all the crypto accelerators installed in the device. The value is cumulative from last reboot of the managed entity. ")
_CcaGlobalOutOctets_Type = Counter64
_CcaGlobalOutOctets_Object = MibScalar
ccaGlobalOutOctets = _CcaGlobalOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 1, 4),
    _CcaGlobalOutOctets_Type()
)
ccaGlobalOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaGlobalOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaGlobalOutOctets.setDescription("The total number of octets output by all the crypto accelerators installed in the device. The value is cumulative from last reboot of the managed entity. ")
_CcaGlobalInPkts_Type = Counter64
_CcaGlobalInPkts_Object = MibScalar
ccaGlobalInPkts = _CcaGlobalInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 1, 5),
    _CcaGlobalInPkts_Type()
)
ccaGlobalInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaGlobalInPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaGlobalInPkts.setDescription("The total number of packets input to all the crypto accelerators installed in the device. The value is cumulative from last reboot of the managed entity. ")
_CcaGlobalOutPkts_Type = Counter64
_CcaGlobalOutPkts_Object = MibScalar
ccaGlobalOutPkts = _CcaGlobalOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 1, 6),
    _CcaGlobalOutPkts_Type()
)
ccaGlobalOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaGlobalOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaGlobalOutPkts.setDescription("The total number of packets output by all the crypto accelerators installed in the device. The value is cumulative from last reboot of the managed entity. ")
_CcaGlobalOutErrPkts_Type = Counter64
_CcaGlobalOutErrPkts_Object = MibScalar
ccaGlobalOutErrPkts = _CcaGlobalOutErrPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 1, 7),
    _CcaGlobalOutErrPkts_Type()
)
ccaGlobalOutErrPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaGlobalOutErrPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaGlobalOutErrPkts.setDescription("The total number of packets output by all the crypto accelerators installed in the device which were found to be generated with errors (checksum errors, other errors). The value is cumulative from last reboot of the managed entity. ")
_CcaAcceleratorTable_Object = MibTable
ccaAcceleratorTable = _CcaAcceleratorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ccaAcceleratorTable.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcceleratorTable.setDescription("The crypto accelerator table. There is one entry in this table for each crypto accelerator installed in the managed device.")
_CcaAcceleratorEntry_Object = MibTableRow
ccaAcceleratorEntry = _CcaAcceleratorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1)
)
ccaAcceleratorEntry.setIndexNames(
    (0, "CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclIndex"),
)
if mibBuilder.loadTexts:
    ccaAcceleratorEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcceleratorEntry.setDescription("Each entry contains the attributes and statistics of a crypto accelerator module installed on the managed device.")


class _CcaAcclIndex_Type(Unsigned32):
    """Custom type ccaAcclIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_CcaAcclIndex_Type.__name__ = "Unsigned32"
_CcaAcclIndex_Object = MibTableColumn
ccaAcclIndex = _CcaAcclIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 1),
    _CcaAcclIndex_Type()
)
ccaAcclIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccaAcclIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclIndex.setDescription("The index uniquely identifying a specific crypto accelerator.")
_CcaAcclEntPhysicalIndex_Type = EntPhysicalIndexOrZero
_CcaAcclEntPhysicalIndex_Object = MibTableColumn
ccaAcclEntPhysicalIndex = _CcaAcclEntPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 2),
    _CcaAcclEntPhysicalIndex_Type()
)
ccaAcclEntPhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclEntPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclEntPhysicalIndex.setDescription("The value of entPhysicalIndex of the module corresponding to this conceptual row or zero, if the module is not an entity listed in 'entPhysicalTable' of rfc2737.")
_CcaAcclStatus_Type = ModuleOperType
_CcaAcclStatus_Object = MibTableColumn
ccaAcclStatus = _CcaAcclStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 3),
    _CcaAcclStatus_Type()
)
ccaAcclStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclStatus.setDescription("The state of the crypto accelerator corresponding to this row.")
_CcaAcclType_Type = CAModuleType
_CcaAcclType_Object = MibTableColumn
ccaAcclType = _CcaAcclType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 4),
    _CcaAcclType_Type()
)
ccaAcclType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclType.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclType.setDescription("The type of the crypto accelerator corresponding to this row.")
_CcaAcclVersion_Type = SnmpAdminString
_CcaAcclVersion_Object = MibTableColumn
ccaAcclVersion = _CcaAcclVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 5),
    _CcaAcclVersion_Type()
)
ccaAcclVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclVersion.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclVersion.setDescription("The version string of the firmware of the crypto accelerator corresponding to this row.")
_CcaAcclSlot_Type = Unsigned32
_CcaAcclSlot_Object = MibTableColumn
ccaAcclSlot = _CcaAcclSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 6),
    _CcaAcclSlot_Type()
)
ccaAcclSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclSlot.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclSlot.setDescription("The slot number of the crypto accelerator corresponding to this row.")
_CcaAcclActiveTime_Type = TimeTicks
_CcaAcclActiveTime_Object = MibTableColumn
ccaAcclActiveTime = _CcaAcclActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 7),
    _CcaAcclActiveTime_Type()
)
ccaAcclActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclActiveTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ccaAcclActiveTime.setDescription("The number of seconds elapsed since the crypto accelerator corresponding to this row transitioned into the 'active' state.")
_CcaAcclInPkts_Type = Counter64
_CcaAcclInPkts_Object = MibTableColumn
ccaAcclInPkts = _CcaAcclInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 8),
    _CcaAcclInPkts_Type()
)
ccaAcclInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclInPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclInPkts.setDescription("The number of packets input to this module for processing since the last reboot of the device.")
_CcaAcclOutPkts_Type = Counter64
_CcaAcclOutPkts_Object = MibTableColumn
ccaAcclOutPkts = _CcaAcclOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 9),
    _CcaAcclOutPkts_Type()
)
ccaAcclOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclOutPkts.setDescription("The number of packets output by this module after processing, since last reboot of the device.")
_CcaAcclOutBadPkts_Type = Counter64
_CcaAcclOutBadPkts_Object = MibTableColumn
ccaAcclOutBadPkts = _CcaAcclOutBadPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 10),
    _CcaAcclOutBadPkts_Type()
)
ccaAcclOutBadPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclOutBadPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclOutBadPkts.setDescription("The number of packets output by this module after processing which had crypto errors, since last reboot of the device.")
_CcaAcclInOctets_Type = Counter64
_CcaAcclInOctets_Object = MibTableColumn
ccaAcclInOctets = _CcaAcclInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 11),
    _CcaAcclInOctets_Type()
)
ccaAcclInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclInOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclInOctets.setDescription("The number of octets input to this module for processing since last reboot of the device.")
_CcaAcclOutOctets_Type = Counter64
_CcaAcclOutOctets_Object = MibTableColumn
ccaAcclOutOctets = _CcaAcclOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 12),
    _CcaAcclOutOctets_Type()
)
ccaAcclOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclOutOctets.setDescription("The number of octets output by this module after processing since last reboot of the device.")
_CcaAcclHashOutboundPkts_Type = Counter64
_CcaAcclHashOutboundPkts_Object = MibTableColumn
ccaAcclHashOutboundPkts = _CcaAcclHashOutboundPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 13),
    _CcaAcclHashOutboundPkts_Type()
)
ccaAcclHashOutboundPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclHashOutboundPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclHashOutboundPkts.setDescription("The number of packets output by this module which were prepared for hash validation since the last reboot of the device. Hash validation is a cryptographic operation used to verify the integrity of a block of data received from a trusted source. ")
_CcaAcclHashOutboundOctets_Type = Counter64
_CcaAcclHashOutboundOctets_Object = MibTableColumn
ccaAcclHashOutboundOctets = _CcaAcclHashOutboundOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 14),
    _CcaAcclHashOutboundOctets_Type()
)
ccaAcclHashOutboundOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclHashOutboundOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclHashOutboundOctets.setDescription("The number of octets output by this module which were prepared for hash validation since the last reboot of the device.")
_CcaAcclHashInboundPkts_Type = Counter64
_CcaAcclHashInboundPkts_Object = MibTableColumn
ccaAcclHashInboundPkts = _CcaAcclHashInboundPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 15),
    _CcaAcclHashInboundPkts_Type()
)
ccaAcclHashInboundPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclHashInboundPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclHashInboundPkts.setDescription("The number of packets input to this module which required hash validation since the last reboot of the device.")
_CcaAcclHashInboundOctets_Type = Counter64
_CcaAcclHashInboundOctets_Object = MibTableColumn
ccaAcclHashInboundOctets = _CcaAcclHashInboundOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 16),
    _CcaAcclHashInboundOctets_Type()
)
ccaAcclHashInboundOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclHashInboundOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclHashInboundOctets.setDescription("The number of octets input to this module which were authenticated using hash validation since the last reboot of the device.")
_CcaAcclEncryptPkts_Type = Counter64
_CcaAcclEncryptPkts_Object = MibTableColumn
ccaAcclEncryptPkts = _CcaAcclEncryptPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 17),
    _CcaAcclEncryptPkts_Type()
)
ccaAcclEncryptPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclEncryptPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclEncryptPkts.setDescription("The number of packets input to this module which required encryption since the last reboot of the device.")
_CcaAcclEncryptOctets_Type = Counter64
_CcaAcclEncryptOctets_Object = MibTableColumn
ccaAcclEncryptOctets = _CcaAcclEncryptOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 18),
    _CcaAcclEncryptOctets_Type()
)
ccaAcclEncryptOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclEncryptOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclEncryptOctets.setDescription("The number of octets input to this module which required encryption since the last reboot of the device.")
_CcaAcclDecryptPkts_Type = Counter64
_CcaAcclDecryptPkts_Object = MibTableColumn
ccaAcclDecryptPkts = _CcaAcclDecryptPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 19),
    _CcaAcclDecryptPkts_Type()
)
ccaAcclDecryptPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclDecryptPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclDecryptPkts.setDescription("The number of packets input to this module which required decryption since the last reboot of the device.")
_CcaAcclDecryptOctets_Type = Counter64
_CcaAcclDecryptOctets_Object = MibTableColumn
ccaAcclDecryptOctets = _CcaAcclDecryptOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 20),
    _CcaAcclDecryptOctets_Type()
)
ccaAcclDecryptOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclDecryptOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclDecryptOctets.setDescription("The number of octets input to this module which required decryption since the last reboot of the device.")
_CcaAcclTransformsTotal_Type = Counter64
_CcaAcclTransformsTotal_Object = MibTableColumn
ccaAcclTransformsTotal = _CcaAcclTransformsTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 21),
    _CcaAcclTransformsTotal_Type()
)
ccaAcclTransformsTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclTransformsTotal.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclTransformsTotal.setDescription("The number of cryptographic transformations performed by this crypto accelerator since the last reboot of the device.")
_CcaAcclDropsPkts_Type = Counter64
_CcaAcclDropsPkts_Object = MibTableColumn
ccaAcclDropsPkts = _CcaAcclDropsPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 22),
    _CcaAcclDropsPkts_Type()
)
ccaAcclDropsPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclDropsPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclDropsPkts.setDescription("The number of packets input to this module which were dropped prior to processing since the last reboot of the device.")
_CcaAcclRandRequests_Type = Counter64
_CcaAcclRandRequests_Object = MibTableColumn
ccaAcclRandRequests = _CcaAcclRandRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 23),
    _CcaAcclRandRequests_Type()
)
ccaAcclRandRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclRandRequests.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclRandRequests.setDescription("The number of requests received by this crypto accelerator to generate random numbers since the last reboot of the device.")
_CcaAcclRandReqFails_Type = Counter64
_CcaAcclRandReqFails_Object = MibTableColumn
ccaAcclRandReqFails = _CcaAcclRandReqFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 24),
    _CcaAcclRandReqFails_Type()
)
ccaAcclRandReqFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclRandReqFails.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclRandReqFails.setDescription("The number of random number requests received by this module which were not fulfilled, counted since the last reboot of the device.")
_CcaAcclDHKeysGenerated_Type = Counter64
_CcaAcclDHKeysGenerated_Object = MibTableColumn
ccaAcclDHKeysGenerated = _CcaAcclDHKeysGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 25),
    _CcaAcclDHKeysGenerated_Type()
)
ccaAcclDHKeysGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclDHKeysGenerated.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclDHKeysGenerated.setDescription("The number of Diffie Hellman key pairs generated by this module since the last reboot.")
_CcaAcclDHDerivedSecretKeys_Type = Counter64
_CcaAcclDHDerivedSecretKeys_Object = MibTableColumn
ccaAcclDHDerivedSecretKeys = _CcaAcclDHDerivedSecretKeys_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 26),
    _CcaAcclDHDerivedSecretKeys_Type()
)
ccaAcclDHDerivedSecretKeys.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclDHDerivedSecretKeys.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclDHDerivedSecretKeys.setDescription("The number of times this module has derived Diffie Hellman secret keys since the last reboot of the device.")
_CcaAcclRSAKeysGenerated_Type = Counter64
_CcaAcclRSAKeysGenerated_Object = MibTableColumn
ccaAcclRSAKeysGenerated = _CcaAcclRSAKeysGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 27),
    _CcaAcclRSAKeysGenerated_Type()
)
ccaAcclRSAKeysGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclRSAKeysGenerated.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclRSAKeysGenerated.setDescription("The number of times a new RSA key pair was generated by this module, counted since the last time this module assumed 'active' status.")
_CcaAcclRSASignings_Type = Counter64
_CcaAcclRSASignings_Object = MibTableColumn
ccaAcclRSASignings = _CcaAcclRSASignings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 28),
    _CcaAcclRSASignings_Type()
)
ccaAcclRSASignings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclRSASignings.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclRSASignings.setDescription("The number of times an RSA Digital Signature has been generated by this module, counted since the last time this module assumed 'active' status.")
_CcaAcclRSAVerifications_Type = Counter64
_CcaAcclRSAVerifications_Object = MibTableColumn
ccaAcclRSAVerifications = _CcaAcclRSAVerifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 29),
    _CcaAcclRSAVerifications_Type()
)
ccaAcclRSAVerifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclRSAVerifications.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclRSAVerifications.setDescription("The number of times an RSA Digital Signature has been verified by this module, counted since the last time this module assumed 'active' status.")
_CcaAcclRSAEncryptPkts_Type = Counter64
_CcaAcclRSAEncryptPkts_Object = MibTableColumn
ccaAcclRSAEncryptPkts = _CcaAcclRSAEncryptPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 30),
    _CcaAcclRSAEncryptPkts_Type()
)
ccaAcclRSAEncryptPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclRSAEncryptPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclRSAEncryptPkts.setDescription("The number of packets input to this module which required RSA encryption, counted since the last time this module assumed 'active' status.")
_CcaAcclRSAEncryptOctets_Type = Counter64
_CcaAcclRSAEncryptOctets_Object = MibTableColumn
ccaAcclRSAEncryptOctets = _CcaAcclRSAEncryptOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 31),
    _CcaAcclRSAEncryptOctets_Type()
)
ccaAcclRSAEncryptOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclRSAEncryptOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclRSAEncryptOctets.setDescription("The number of octets input to this module which required RSA encryption, counted since the last time this module assumed 'active' status.")
_CcaAcclRSADecryptPkts_Type = Counter64
_CcaAcclRSADecryptPkts_Object = MibTableColumn
ccaAcclRSADecryptPkts = _CcaAcclRSADecryptPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 32),
    _CcaAcclRSADecryptPkts_Type()
)
ccaAcclRSADecryptPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclRSADecryptPkts.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclRSADecryptPkts.setDescription("The number of packets input to this module which required RSA decryption, counted since the last time this module assumed 'active' status.")
_CcaAcclRSADecryptOctets_Type = Counter64
_CcaAcclRSADecryptOctets_Object = MibTableColumn
ccaAcclRSADecryptOctets = _CcaAcclRSADecryptOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 33),
    _CcaAcclRSADecryptOctets_Type()
)
ccaAcclRSADecryptOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclRSADecryptOctets.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclRSADecryptOctets.setDescription("The number of octets input to this module which required RSA decryption, counted since the last time this module assumed 'active' status.")
_CcaAcclDSAKeysGenerated_Type = Counter64
_CcaAcclDSAKeysGenerated_Object = MibTableColumn
ccaAcclDSAKeysGenerated = _CcaAcclDSAKeysGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 34),
    _CcaAcclDSAKeysGenerated_Type()
)
ccaAcclDSAKeysGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclDSAKeysGenerated.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclDSAKeysGenerated.setDescription("The number of times DSA key pair has been generated by this module, counted since the last time this module assumed 'active' status.")
_CcaAcclDSASignings_Type = Counter64
_CcaAcclDSASignings_Object = MibTableColumn
ccaAcclDSASignings = _CcaAcclDSASignings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 35),
    _CcaAcclDSASignings_Type()
)
ccaAcclDSASignings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclDSASignings.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclDSASignings.setDescription("The number of times DSA signature has been generated by this module, counted since the last time this module assumed 'active' status.")
_CcaAcclDSAVerifications_Type = Counter64
_CcaAcclDSAVerifications_Object = MibTableColumn
ccaAcclDSAVerifications = _CcaAcclDSAVerifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 36),
    _CcaAcclDSAVerifications_Type()
)
ccaAcclDSAVerifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclDSAVerifications.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclDSAVerifications.setDescription("The number of times DSA signature has been verified by this module, counted since the last time this module assumed 'active' status.")
_CcaAcclOutboundSSLRecords_Type = Counter64
_CcaAcclOutboundSSLRecords_Object = MibTableColumn
ccaAcclOutboundSSLRecords = _CcaAcclOutboundSSLRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 37),
    _CcaAcclOutboundSSLRecords_Type()
)
ccaAcclOutboundSSLRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclOutboundSSLRecords.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclOutboundSSLRecords.setDescription("The number of combined outbound hash/encrypt SSL records processed by this module, counted since the last time this module assumed 'active' status.")
_CcaAcclInboundSSLRecords_Type = Counter64
_CcaAcclInboundSSLRecords_Object = MibTableColumn
ccaAcclInboundSSLRecords = _CcaAcclInboundSSLRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 2, 1, 38),
    _CcaAcclInboundSSLRecords_Type()
)
ccaAcclInboundSSLRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaAcclInboundSSLRecords.setStatus("current")
if mibBuilder.loadTexts:
    ccaAcclInboundSSLRecords.setDescription("The number of combined inbound hash/encrypt SSL records processed by this module, counted since the last time this module assumed 'active' status.")
_CcaProtocolActivity_ObjectIdentity = ObjectIdentity
ccaProtocolActivity = _CcaProtocolActivity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3)
)
_CcaProtocolStatsTable_Object = MibTable
ccaProtocolStatsTable = _CcaProtocolStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    ccaProtocolStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtocolStatsTable.setDescription("The crypto accelerator statistics catalogued by security protocol causing the activity. There is only entry in this table for each security protocol listed in the textual convention 'CAProtocolType'.")
_CcaProtocolStatsEntry_Object = MibTableRow
ccaProtocolStatsEntry = _CcaProtocolStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1)
)
ccaProtocolStatsEntry.setIndexNames(
    (0, "CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtId"),
)
if mibBuilder.loadTexts:
    ccaProtocolStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtocolStatsEntry.setDescription("Each entry contains the statistics corresponding to a specific security protocol.")
_CcaProtId_Type = CAProtocolType
_CcaProtId_Object = MibTableColumn
ccaProtId = _CcaProtId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 1),
    _CcaProtId_Type()
)
ccaProtId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccaProtId.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtId.setDescription("The index uniquely identifies the security protocol for which this row summarizes the statistics.")
_CcaProtPktEncryptsReqs_Type = Counter64
_CcaProtPktEncryptsReqs_Object = MibTableColumn
ccaProtPktEncryptsReqs = _CcaProtPktEncryptsReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 2),
    _CcaProtPktEncryptsReqs_Type()
)
ccaProtPktEncryptsReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtPktEncryptsReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtPktEncryptsReqs.setDescription("The number of payload encrypt requests received by the crypto accelerators from this security protocol, counted since the last reboot of the device.")
_CcaProtPktDecryptsReqs_Type = Counter64
_CcaProtPktDecryptsReqs_Object = MibTableColumn
ccaProtPktDecryptsReqs = _CcaProtPktDecryptsReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 3),
    _CcaProtPktDecryptsReqs_Type()
)
ccaProtPktDecryptsReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtPktDecryptsReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtPktDecryptsReqs.setDescription("The number of payload decrypt requests received by the crypto accelerators from this security protocol, counted since the last reboot of the device.")
_CcaProtHmacCalcReqs_Type = Counter64
_CcaProtHmacCalcReqs_Object = MibTableColumn
ccaProtHmacCalcReqs = _CcaProtHmacCalcReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 4),
    _CcaProtHmacCalcReqs_Type()
)
ccaProtHmacCalcReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtHmacCalcReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtHmacCalcReqs.setDescription("The number of times keyed HMAC calculation requests were received by the crypto accelerators due to the operation of this security protocol, counted since the last reboot of the device.")
_CcaProtSaCreateReqs_Type = Counter64
_CcaProtSaCreateReqs_Object = MibTableColumn
ccaProtSaCreateReqs = _CcaProtSaCreateReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 5),
    _CcaProtSaCreateReqs_Type()
)
ccaProtSaCreateReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtSaCreateReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtSaCreateReqs.setDescription("The number of times requests for creation of security associations were received by the crypto accelerators from this security protocol, counted since the last reboot of the device.")
_CcaProtSaRekeyReqs_Type = Counter64
_CcaProtSaRekeyReqs_Object = MibTableColumn
ccaProtSaRekeyReqs = _CcaProtSaRekeyReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 6),
    _CcaProtSaRekeyReqs_Type()
)
ccaProtSaRekeyReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtSaRekeyReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtSaRekeyReqs.setDescription("The number of times requests for rekeying of existing security associations were received by the crypto accelerators from this security protocol, counted since the last reboot of the device.")
_CcaProtSaDeleteReqs_Type = Counter64
_CcaProtSaDeleteReqs_Object = MibTableColumn
ccaProtSaDeleteReqs = _CcaProtSaDeleteReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 7),
    _CcaProtSaDeleteReqs_Type()
)
ccaProtSaDeleteReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtSaDeleteReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtSaDeleteReqs.setDescription("The number of times requests for deletion of security associations were received by the crypto accelerators from this security protocol, counted since the last reboot of the device.")
_CcaProtPktEncapReqs_Type = Counter64
_CcaProtPktEncapReqs_Object = MibTableColumn
ccaProtPktEncapReqs = _CcaProtPktEncapReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 8),
    _CcaProtPktEncapReqs_Type()
)
ccaProtPktEncapReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtPktEncapReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtPktEncapReqs.setDescription("The number of times requests for payload encapsulation were received by the crypto accelerators from this security protocol, counted since the last reboot of the device.")
_CcaProtPktDecapReqs_Type = Counter64
_CcaProtPktDecapReqs_Object = MibTableColumn
ccaProtPktDecapReqs = _CcaProtPktDecapReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 9),
    _CcaProtPktDecapReqs_Type()
)
ccaProtPktDecapReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtPktDecapReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtPktDecapReqs.setDescription("The number of times requests for payload decapsulation were received by the crypto accelerators from this security protocol, counted since the last reboot of the device.")
_CcaProtNextPhaseKeyAllocReqs_Type = Counter64
_CcaProtNextPhaseKeyAllocReqs_Object = MibTableColumn
ccaProtNextPhaseKeyAllocReqs = _CcaProtNextPhaseKeyAllocReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 10),
    _CcaProtNextPhaseKeyAllocReqs_Type()
)
ccaProtNextPhaseKeyAllocReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtNextPhaseKeyAllocReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtNextPhaseKeyAllocReqs.setDescription("The number of times requests for allocation of keys for the next phase of the protocol operation which were received by the crypto accelerators from this security protocol, counted since the last reboot of the device. As an example, for IKE, this would identify the number of times key allocation requests for Quick Mode were received by the crypto accelerator from the IKE protocol engine.")
_CcaProtRndGenReqs_Type = Counter64
_CcaProtRndGenReqs_Object = MibTableColumn
ccaProtRndGenReqs = _CcaProtRndGenReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 11),
    _CcaProtRndGenReqs_Type()
)
ccaProtRndGenReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtRndGenReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtRndGenReqs.setDescription("The number of times requests for generation of random number(s) were received by the crypto accelerators from this security protocol, counted since the last reboot of the device.")
_CcaProtFailedReqs_Type = Counter64
_CcaProtFailedReqs_Object = MibTableColumn
ccaProtFailedReqs = _CcaProtFailedReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 2, 3, 1, 1, 12),
    _CcaProtFailedReqs_Type()
)
ccaProtFailedReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaProtFailedReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccaProtFailedReqs.setDescription("The number of times requests received from this security protocol could not be fulfilled, counted since the last reboot of the device.")
_CcaAcNotifCntl_ObjectIdentity = ObjectIdentity
ccaAcNotifCntl = _CcaAcNotifCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 3)
)
_CcaNotifCntlAcclInserted_Type = TruthValue
_CcaNotifCntlAcclInserted_Object = MibScalar
ccaNotifCntlAcclInserted = _CcaNotifCntlAcclInserted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 3, 1),
    _CcaNotifCntlAcclInserted_Type()
)
ccaNotifCntlAcclInserted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccaNotifCntlAcclInserted.setStatus("current")
if mibBuilder.loadTexts:
    ccaNotifCntlAcclInserted.setDescription("This variable controls the generation of 'ciscoCryAccelInserted' notification. When this variable is set to 'true', generation of the notification is enabled. When this variable is set to 'false', generation of the notification is disabled. ")
_CcaNotifCntlAcclRemoved_Type = TruthValue
_CcaNotifCntlAcclRemoved_Object = MibScalar
ccaNotifCntlAcclRemoved = _CcaNotifCntlAcclRemoved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 3, 2),
    _CcaNotifCntlAcclRemoved_Type()
)
ccaNotifCntlAcclRemoved.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccaNotifCntlAcclRemoved.setStatus("current")
if mibBuilder.loadTexts:
    ccaNotifCntlAcclRemoved.setDescription("This variable controls the generation of 'ciscoCryAccelRemoved' notification. When this variable is set to 'true', generation of the notification is enabled. When this variable is set to 'false', generation of the notification is disabled. ")
_CcaNotifCntlAcclOperational_Type = TruthValue
_CcaNotifCntlAcclOperational_Object = MibScalar
ccaNotifCntlAcclOperational = _CcaNotifCntlAcclOperational_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 3, 3),
    _CcaNotifCntlAcclOperational_Type()
)
ccaNotifCntlAcclOperational.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccaNotifCntlAcclOperational.setStatus("current")
if mibBuilder.loadTexts:
    ccaNotifCntlAcclOperational.setDescription("This variable controls the generation of 'ciscoCryAccelOperational' notification. When this variable is set to 'true', generation of the notification is enabled. When this variable is set to 'false', generation of the notification is disabled. ")


class _CcaNotifCntlAcclDisabled_Type(TruthValue):
    """Custom type ccaNotifCntlAcclDisabled based on TruthValue"""
    defaultValue = 2


_CcaNotifCntlAcclDisabled_Type.__name__ = "TruthValue"
_CcaNotifCntlAcclDisabled_Object = MibScalar
ccaNotifCntlAcclDisabled = _CcaNotifCntlAcclDisabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 1, 3, 4),
    _CcaNotifCntlAcclDisabled_Type()
)
ccaNotifCntlAcclDisabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccaNotifCntlAcclDisabled.setStatus("current")
if mibBuilder.loadTexts:
    ccaNotifCntlAcclDisabled.setDescription("This variable controls the generation of 'ciscoCryAccelDisabled' notification. When this variable is set to 'true', generation of the notification is enabled. When this variable is set to 'false', generation of the notification is disabled. ")
_CiscoCryAccleratorMIBConform_ObjectIdentity = ObjectIdentity
ciscoCryAccleratorMIBConform = _CiscoCryAccleratorMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2)
)
_CiscoCryAccelMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCryAccelMIBCompliances = _CiscoCryAccelMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2, 1)
)
_CiscoCryAccelMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCryAccelMIBGroups = _CiscoCryAccelMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2, 2)
)

# Managed Objects groups

ciscoCryAccCapacityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2, 2, 1)
)
ciscoCryAccCapacityGroup.setObjects(
      *(("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaSupportsHwCrypto"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaSupportsModularHwCrypto"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaMaxAccelerators"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaMaxCryptoThroughput"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaMaxCryptoConnections"))
)
if mibBuilder.loadTexts:
    ciscoCryAccCapacityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCryAccCapacityGroup.setDescription("This group consists of all the MIB variables defined under crAcCapacity using which the management station may determine the limits of capacity of the managed device with regards to the support of crypto accelerators.")

ciscoCryAccSummaryActivityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2, 2, 2)
)
ciscoCryAccSummaryActivityGroup.setObjects(
      *(("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaGlobalNumActiveAccelerators"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaGlobalNumNonOperAccelerators"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaGlobalInOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaGlobalOutOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaGlobalInPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaGlobalOutPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaGlobalOutErrPkts"))
)
if mibBuilder.loadTexts:
    ciscoCryAccSummaryActivityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCryAccSummaryActivityGroup.setDescription("This group consists of the counters which model the summary activity of the crypto accelerators in the managed entity.")

ciscoCryAccModuleActivityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2, 2, 3)
)
ciscoCryAccModuleActivityGroup.setObjects(
      *(("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclEntPhysicalIndex"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclStatus"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclType"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclVersion"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclSlot"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclActiveTime"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclInPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclOutPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclOutBadPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclInOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclOutOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclHashOutboundPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclHashOutboundOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclHashInboundPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclHashInboundOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclEncryptPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclEncryptOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclDecryptPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclDecryptOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclTransformsTotal"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclDropsPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclRandRequests"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclRandReqFails"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclDHKeysGenerated"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclDHDerivedSecretKeys"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclRSAKeysGenerated"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclRSASignings"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclRSAVerifications"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclRSAEncryptPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclRSAEncryptOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclRSADecryptPkts"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclRSADecryptOctets"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclDSAKeysGenerated"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclDSASignings"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclDSAVerifications"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclOutboundSSLRecords"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclInboundSSLRecords"))
)
if mibBuilder.loadTexts:
    ciscoCryAccModuleActivityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCryAccModuleActivityGroup.setDescription("This group consists of the counters which model the summary activity of the crypto accelerators in the managed entity. Following are definitions of some terms used in this compliance group: Crypto Accelerator 'Crypto Accelerator' denotes a hardware or software device which the managed entity uses to offload some or all computations pertaining to cryptographic operations. A crypto accelerator module may be implemented as a Field Removable Unit or an integrated hardware element such an Application Specific Integrated Chip (ASIC). Module The term 'Module' has been used in this MIB to denote a hardware crypto accelerator. Diffie-Hellman The Diffie-Hellman key agreement protocol (also called exponential key agreement) was developed by Diffie and Hellman in 1976. The protocol allows two users to exchange a secret key over an insecure medium without any prior secrets. RSA An Internet encryption and authentication system that uses an algorithm developed in 1977 by Ron Rivest, Adi Shamir, and Leonard Adleman. DSS Digital Signature Standard (DSS) is the digital signature algorithm (DSA) developed by the U.S. National Security Agency (NSA) to generate a digital signature for the authentication of electronic documents. IPsec IP security protocol. SSL Secure Socket Layer Protocol. SSH Secure Shell Protocol. PKI Public Key Infrastructure ")

ciscoCryAccProtocolActivityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2, 2, 4)
)
ciscoCryAccProtocolActivityGroup.setObjects(
      *(("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtPktEncryptsReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtPktDecryptsReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtHmacCalcReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtSaCreateReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtSaRekeyReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtSaDeleteReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtPktEncapReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtPktDecapReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtNextPhaseKeyAllocReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtRndGenReqs"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaProtFailedReqs"))
)
if mibBuilder.loadTexts:
    ciscoCryAccProtocolActivityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCryAccProtocolActivityGroup.setDescription("This group consists of the counters which model the protocol-specific activity of the crypto accelerators in the managed entity.")

ciscoCryAccNotifsCntlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2, 2, 5)
)
ciscoCryAccNotifsCntlGroup.setObjects(
      *(("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaNotifCntlAcclInserted"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaNotifCntlAcclRemoved"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaNotifCntlAcclOperational"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaNotifCntlAcclDisabled"))
)
if mibBuilder.loadTexts:
    ciscoCryAccNotifsCntlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCryAccNotifsCntlGroup.setDescription("This group consists of all the MIB variables which allow the network management station to control the emission of the notifications defined in this MIB. Per a different compliance clause dfined in this module, the agent is not required to provide write access to these MIB variables.")


# Notification objects

ciscoCryAccelInserted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 0, 1)
)
ciscoCryAccelInserted.setObjects(
    ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclSlot")
)
if mibBuilder.loadTexts:
    ciscoCryAccelInserted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCryAccelInserted.setDescription("A crypto accelerator module has been inserted into the managed device. ")

ciscoCryAccelRemoved = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 0, 2)
)
ciscoCryAccelRemoved.setObjects(
    ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclSlot")
)
if mibBuilder.loadTexts:
    ciscoCryAccelRemoved.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCryAccelRemoved.setDescription("A crypto accelerator module has been removed from the managed device. ")

ciscoCryAccelOperational = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 0, 3)
)
ciscoCryAccelOperational.setObjects(
    ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclSlot")
)
if mibBuilder.loadTexts:
    ciscoCryAccelOperational.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCryAccelOperational.setDescription("A crypto accelerator module has become operational.")

ciscoCryAccelDisabled = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 0, 4)
)
ciscoCryAccelDisabled.setObjects(
      *(("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclSlot"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclStatus"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ccaAcclActiveTime"))
)
if mibBuilder.loadTexts:
    ciscoCryAccelDisabled.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCryAccelDisabled.setDescription("A crypto accelerator module has become non-operational.")


# Notifications groups

ciscoCryAccNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2, 2, 6)
)
ciscoCryAccNotifsGroup.setObjects(
      *(("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccelInserted"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccelRemoved"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccelOperational"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccelDisabled"))
)
if mibBuilder.loadTexts:
    ciscoCryAccNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCryAccNotifsGroup.setDescription("This group consists of all the notifications defined to signal the change in status and operation of crypto accelerator modules.")


# Agent capabilities


# Module compliance

ciscoCryAccelMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 467, 2, 1, 1)
)
ciscoCryAccelMIBCompliance.setObjects(
      *(("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccCapacityGroup"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccSummaryActivityGroup"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccModuleActivityGroup"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccProtocolActivityGroup"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccNotifsGroup"),
        ("CISCO-CRYPTO-ACCELERATOR-MIB", "ciscoCryAccNotifsCntlGroup"))
)
if mibBuilder.loadTexts:
    ciscoCryAccelMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCryAccelMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO Crypto Accelerator MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CRYPTO-ACCELERATOR-MIB",
    **{"CAModuleType": CAModuleType,
       "CAModuleCount": CAModuleCount,
       "CAProtocolType": CAProtocolType,
       "ciscoCryptoAcceleratorMIB": ciscoCryptoAcceleratorMIB,
       "ciscoCryAcceleratorMIBNotifs": ciscoCryAcceleratorMIBNotifs,
       "ciscoCryAccelInserted": ciscoCryAccelInserted,
       "ciscoCryAccelRemoved": ciscoCryAccelRemoved,
       "ciscoCryAccelOperational": ciscoCryAccelOperational,
       "ciscoCryAccelDisabled": ciscoCryAccelDisabled,
       "ciscoCryAcceleratorMIBObjects": ciscoCryAcceleratorMIBObjects,
       "ccaCapability": ccaCapability,
       "ccaSupportsHwCrypto": ccaSupportsHwCrypto,
       "ccaSupportsModularHwCrypto": ccaSupportsModularHwCrypto,
       "ccaMaxAccelerators": ccaMaxAccelerators,
       "ccaMaxCryptoThroughput": ccaMaxCryptoThroughput,
       "ccaMaxCryptoConnections": ccaMaxCryptoConnections,
       "ccaActivity": ccaActivity,
       "ccaGlobalStats": ccaGlobalStats,
       "ccaGlobalNumActiveAccelerators": ccaGlobalNumActiveAccelerators,
       "ccaGlobalNumNonOperAccelerators": ccaGlobalNumNonOperAccelerators,
       "ccaGlobalInOctets": ccaGlobalInOctets,
       "ccaGlobalOutOctets": ccaGlobalOutOctets,
       "ccaGlobalInPkts": ccaGlobalInPkts,
       "ccaGlobalOutPkts": ccaGlobalOutPkts,
       "ccaGlobalOutErrPkts": ccaGlobalOutErrPkts,
       "ccaAcceleratorTable": ccaAcceleratorTable,
       "ccaAcceleratorEntry": ccaAcceleratorEntry,
       "ccaAcclIndex": ccaAcclIndex,
       "ccaAcclEntPhysicalIndex": ccaAcclEntPhysicalIndex,
       "ccaAcclStatus": ccaAcclStatus,
       "ccaAcclType": ccaAcclType,
       "ccaAcclVersion": ccaAcclVersion,
       "ccaAcclSlot": ccaAcclSlot,
       "ccaAcclActiveTime": ccaAcclActiveTime,
       "ccaAcclInPkts": ccaAcclInPkts,
       "ccaAcclOutPkts": ccaAcclOutPkts,
       "ccaAcclOutBadPkts": ccaAcclOutBadPkts,
       "ccaAcclInOctets": ccaAcclInOctets,
       "ccaAcclOutOctets": ccaAcclOutOctets,
       "ccaAcclHashOutboundPkts": ccaAcclHashOutboundPkts,
       "ccaAcclHashOutboundOctets": ccaAcclHashOutboundOctets,
       "ccaAcclHashInboundPkts": ccaAcclHashInboundPkts,
       "ccaAcclHashInboundOctets": ccaAcclHashInboundOctets,
       "ccaAcclEncryptPkts": ccaAcclEncryptPkts,
       "ccaAcclEncryptOctets": ccaAcclEncryptOctets,
       "ccaAcclDecryptPkts": ccaAcclDecryptPkts,
       "ccaAcclDecryptOctets": ccaAcclDecryptOctets,
       "ccaAcclTransformsTotal": ccaAcclTransformsTotal,
       "ccaAcclDropsPkts": ccaAcclDropsPkts,
       "ccaAcclRandRequests": ccaAcclRandRequests,
       "ccaAcclRandReqFails": ccaAcclRandReqFails,
       "ccaAcclDHKeysGenerated": ccaAcclDHKeysGenerated,
       "ccaAcclDHDerivedSecretKeys": ccaAcclDHDerivedSecretKeys,
       "ccaAcclRSAKeysGenerated": ccaAcclRSAKeysGenerated,
       "ccaAcclRSASignings": ccaAcclRSASignings,
       "ccaAcclRSAVerifications": ccaAcclRSAVerifications,
       "ccaAcclRSAEncryptPkts": ccaAcclRSAEncryptPkts,
       "ccaAcclRSAEncryptOctets": ccaAcclRSAEncryptOctets,
       "ccaAcclRSADecryptPkts": ccaAcclRSADecryptPkts,
       "ccaAcclRSADecryptOctets": ccaAcclRSADecryptOctets,
       "ccaAcclDSAKeysGenerated": ccaAcclDSAKeysGenerated,
       "ccaAcclDSASignings": ccaAcclDSASignings,
       "ccaAcclDSAVerifications": ccaAcclDSAVerifications,
       "ccaAcclOutboundSSLRecords": ccaAcclOutboundSSLRecords,
       "ccaAcclInboundSSLRecords": ccaAcclInboundSSLRecords,
       "ccaProtocolActivity": ccaProtocolActivity,
       "ccaProtocolStatsTable": ccaProtocolStatsTable,
       "ccaProtocolStatsEntry": ccaProtocolStatsEntry,
       "ccaProtId": ccaProtId,
       "ccaProtPktEncryptsReqs": ccaProtPktEncryptsReqs,
       "ccaProtPktDecryptsReqs": ccaProtPktDecryptsReqs,
       "ccaProtHmacCalcReqs": ccaProtHmacCalcReqs,
       "ccaProtSaCreateReqs": ccaProtSaCreateReqs,
       "ccaProtSaRekeyReqs": ccaProtSaRekeyReqs,
       "ccaProtSaDeleteReqs": ccaProtSaDeleteReqs,
       "ccaProtPktEncapReqs": ccaProtPktEncapReqs,
       "ccaProtPktDecapReqs": ccaProtPktDecapReqs,
       "ccaProtNextPhaseKeyAllocReqs": ccaProtNextPhaseKeyAllocReqs,
       "ccaProtRndGenReqs": ccaProtRndGenReqs,
       "ccaProtFailedReqs": ccaProtFailedReqs,
       "ccaAcNotifCntl": ccaAcNotifCntl,
       "ccaNotifCntlAcclInserted": ccaNotifCntlAcclInserted,
       "ccaNotifCntlAcclRemoved": ccaNotifCntlAcclRemoved,
       "ccaNotifCntlAcclOperational": ccaNotifCntlAcclOperational,
       "ccaNotifCntlAcclDisabled": ccaNotifCntlAcclDisabled,
       "ciscoCryAccleratorMIBConform": ciscoCryAccleratorMIBConform,
       "ciscoCryAccelMIBCompliances": ciscoCryAccelMIBCompliances,
       "ciscoCryAccelMIBCompliance": ciscoCryAccelMIBCompliance,
       "ciscoCryAccelMIBGroups": ciscoCryAccelMIBGroups,
       "ciscoCryAccCapacityGroup": ciscoCryAccCapacityGroup,
       "ciscoCryAccSummaryActivityGroup": ciscoCryAccSummaryActivityGroup,
       "ciscoCryAccModuleActivityGroup": ciscoCryAccModuleActivityGroup,
       "ciscoCryAccProtocolActivityGroup": ciscoCryAccProtocolActivityGroup,
       "ciscoCryAccNotifsCntlGroup": ciscoCryAccNotifsCntlGroup,
       "ciscoCryAccNotifsGroup": ciscoCryAccNotifsGroup}
)
