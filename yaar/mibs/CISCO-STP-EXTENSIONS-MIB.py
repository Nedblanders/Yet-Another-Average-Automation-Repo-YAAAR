# SNMP MIB module (CISCO-STP-EXTENSIONS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-STP-EXTENSIONS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:06:04 2026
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

(dot1dStpPortEntry,) = mibBuilder.importSymbols(
    "BRIDGE-MIB",
    "dot1dStpPortEntry")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(VlanIndex,
 vlanTrunkPortEntry,
 vtpVlanEditEntry,
 vtpVlanEntry) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex",
    "vlanTrunkPortEntry",
    "vtpVlanEditEntry",
    "vtpVlanEntry")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoStpExtensionsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82)
)
if mibBuilder.loadTexts:
    ciscoStpExtensionsMIB.setRevisions(
        ("2017-08-24 00:00",
         "2014-07-10 00:00",
         "2013-03-07 00:00",
         "2005-12-20 00:00",
         "2005-04-12 00:00",
         "2004-07-21 00:00",
         "2004-04-08 00:00",
         "2004-01-14 00:00",
         "2003-10-23 00:00",
         "2002-07-11 00:00",
         "2001-12-06 00:00",
         "2001-09-14 00:00",
         "2001-06-20 00:00",
         "2001-04-12 00:00",
         "2000-05-23 00:00",
         "2000-03-21 00:00",
         "1997-11-10 12:00",
         "1997-08-19 12:00")
    )
if mibBuilder.loadTexts:
    ciscoStpExtensionsMIB.setLastUpdated("201708240000Z")
if mibBuilder.loadTexts:
    ciscoStpExtensionsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoStpExtensionsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wbu@cisco.com")
if mibBuilder.loadTexts:
    ciscoStpExtensionsMIB.setDescription("The MIB module for managing Cisco extensions to the 802.1D Spanning Tree Protocol (STP).")


# Types definitions


# TEXTUAL-CONVENTIONS



class StpxMSTConfigurationDigest(TextualConvention, OctetString):
    status = "current"
    displayHint = "1x"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16

    if mibBuilder.loadTexts:
        description = "Represents an MST configuration digest."


# MIB Managed Objects in the order of their OIDs

_StpxObjects_ObjectIdentity = ObjectIdentity
stpxObjects = _StpxObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1)
)
_StpxUplinkFastObjects_ObjectIdentity = ObjectIdentity
stpxUplinkFastObjects = _StpxUplinkFastObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 1)
)
_StpxUplinkFastEnabled_Type = TruthValue
_StpxUplinkFastEnabled_Object = MibScalar
stpxUplinkFastEnabled = _StpxUplinkFastEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 1, 1),
    _StpxUplinkFastEnabled_Type()
)
stpxUplinkFastEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxUplinkFastEnabled.setStatus("current")
if mibBuilder.loadTexts:
    stpxUplinkFastEnabled.setDescription("An indication of whether the UplinkFast capability is administratively enabled on the device. If the platform does not support configuration of this object when the object value of stpxSpanningTreeType is mst(4), then this object is not instantiated.")
_StpxUplinkFastTransitions_Type = Counter32
_StpxUplinkFastTransitions_Object = MibScalar
stpxUplinkFastTransitions = _StpxUplinkFastTransitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 1, 2),
    _StpxUplinkFastTransitions_Type()
)
stpxUplinkFastTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxUplinkFastTransitions.setStatus("current")
if mibBuilder.loadTexts:
    stpxUplinkFastTransitions.setUnits("transitions")
if mibBuilder.loadTexts:
    stpxUplinkFastTransitions.setDescription("The cumulative number of UplinkFast transitions (from the STP 'Blocking' state directly to the STP 'Forwarding' state). All transitions are included in this counter, irrespective of the instance of the Spanning Tree Protocol on which they occur. If the platform supports the stpxUplinkFastOperEnabled object, then this object is not instantiated when the object value of stpxUplinkFastOperEnabled is false(2). If the platform does not support the stpxUplinkFastOperEnabled object, then this object is not instantiated when the object value of stpxSpanningTreeType is mst(4).")


class _StpxUplinkStationLearningGenRate_Type(Integer32):
    """Custom type stpxUplinkStationLearningGenRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32000),
    )


_StpxUplinkStationLearningGenRate_Type.__name__ = "Integer32"
_StpxUplinkStationLearningGenRate_Object = MibScalar
stpxUplinkStationLearningGenRate = _StpxUplinkStationLearningGenRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 1, 3),
    _StpxUplinkStationLearningGenRate_Type()
)
stpxUplinkStationLearningGenRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxUplinkStationLearningGenRate.setStatus("current")
if mibBuilder.loadTexts:
    stpxUplinkStationLearningGenRate.setUnits("frames")
if mibBuilder.loadTexts:
    stpxUplinkStationLearningGenRate.setDescription("The maximum number of station-learning frames that this device will generate in each 100 milli-second period after a UplinkFast transition. By configuring this object, the network administrator can limit the rate at which station-learning frames are generated. If the platform does not support configuration of this object when the object value of stpxSpanningTreeType is mst(4), then this object is not instantiated.")
_StpxUplinkStationLearningFrames_Type = Counter32
_StpxUplinkStationLearningFrames_Object = MibScalar
stpxUplinkStationLearningFrames = _StpxUplinkStationLearningFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 1, 4),
    _StpxUplinkStationLearningFrames_Type()
)
stpxUplinkStationLearningFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxUplinkStationLearningFrames.setStatus("current")
if mibBuilder.loadTexts:
    stpxUplinkStationLearningFrames.setUnits("frames")
if mibBuilder.loadTexts:
    stpxUplinkStationLearningFrames.setDescription("The cumulative number of station-learning frames generated due to UplinkFast transitions. All generated station-learning frames are included in this counter, irrespective of the instance of the Spanning Tree Protocol on which the UplinkFast transition occurred. If the platform supports the stpxUplinkFastOperEnabled object, then this object is not instantiated when the object value of stpxUplinkFastOperEnabled is false(2). If the platform does not support the stpxUplinkFastOperEnabled object, then this object is not instantiated when the object value of stpxSpanningTreeType is mst(4).")
_StpxUplinkFastOperEnabled_Type = TruthValue
_StpxUplinkFastOperEnabled_Object = MibScalar
stpxUplinkFastOperEnabled = _StpxUplinkFastOperEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 1, 5),
    _StpxUplinkFastOperEnabled_Type()
)
stpxUplinkFastOperEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxUplinkFastOperEnabled.setStatus("current")
if mibBuilder.loadTexts:
    stpxUplinkFastOperEnabled.setDescription("An indication of whether the UplinkFast capability is operationally enabled on the device.")
_StpxVlanObjects_ObjectIdentity = ObjectIdentity
stpxVlanObjects = _StpxVlanObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2)
)
_StpxPreferredVlansTable_Object = MibTable
stpxPreferredVlansTable = _StpxPreferredVlansTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 1)
)
if mibBuilder.loadTexts:
    stpxPreferredVlansTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredVlansTable.setDescription("The table containing indications of which VLANs are preferred on which VLAN trunk ports. The preferred VLANs on a trunk port have a lower Path Cost value compared with the VLANs on the trunk not in the preferred list. If the value of stpxSpanningTreeType is neither pvstPlus(1) nor rapidPvstPlus(5), the configuration in this table has no effect.")
_StpxPreferredVlansEntry_Object = MibTableRow
stpxPreferredVlansEntry = _StpxPreferredVlansEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    stpxPreferredVlansEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredVlansEntry.setDescription("An entry indicating which VLANs are preferred on a specific VLAN trunk port.")


class _StpxPreferredVlansMap_Type(OctetString):
    """Custom type stpxPreferredVlansMap based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(128, 128),
    )
    fixed_length = 128


_StpxPreferredVlansMap_Type.__name__ = "OctetString"
_StpxPreferredVlansMap_Object = MibTableColumn
stpxPreferredVlansMap = _StpxPreferredVlansMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 1, 1, 1),
    _StpxPreferredVlansMap_Type()
)
stpxPreferredVlansMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxPreferredVlansMap.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredVlansMap.setDescription("A string of octets containing one bit per VLAN in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is preferred on this trunk port, then the bit corresponding to that VLAN is set to '1'. The default value is 128 bytes of zeros. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _StpxPreferredVlansMap2k_Type(OctetString):
    """Custom type stpxPreferredVlansMap2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxPreferredVlansMap2k_Type.__name__ = "OctetString"
_StpxPreferredVlansMap2k_Object = MibTableColumn
stpxPreferredVlansMap2k = _StpxPreferredVlansMap2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 1, 1, 2),
    _StpxPreferredVlansMap2k_Type()
)
stpxPreferredVlansMap2k.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxPreferredVlansMap2k.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredVlansMap2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 1024 through 2047 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 1024 through 1031; the second octet to VLANs 1032 through 1039; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is preferred on this trunk port, then the bit corresponding to that VLAN is set to '1'. The default value is 128 bytes of zeros. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _StpxPreferredVlansMap3k_Type(OctetString):
    """Custom type stpxPreferredVlansMap3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxPreferredVlansMap3k_Type.__name__ = "OctetString"
_StpxPreferredVlansMap3k_Object = MibTableColumn
stpxPreferredVlansMap3k = _StpxPreferredVlansMap3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 1, 1, 3),
    _StpxPreferredVlansMap3k_Type()
)
stpxPreferredVlansMap3k.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxPreferredVlansMap3k.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredVlansMap3k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 3071 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is preferred on this trunk port, then the bit corresponding to that VLAN is set to '1'. The default value is 128 bytes of zeros. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _StpxPreferredVlansMap4k_Type(OctetString):
    """Custom type stpxPreferredVlansMap4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxPreferredVlansMap4k_Type.__name__ = "OctetString"
_StpxPreferredVlansMap4k_Object = MibTableColumn
stpxPreferredVlansMap4k = _StpxPreferredVlansMap4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 1, 1, 4),
    _StpxPreferredVlansMap4k_Type()
)
stpxPreferredVlansMap4k.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxPreferredVlansMap4k.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredVlansMap4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 3072 through 4095 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 3072 through 3079; the second octet to VLANs 3080 through 3087; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is preferred on this trunk port, then the bit corresponding to that VLAN is set to '1'. The default value is 128 bytes of zeros. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")
_StpxPVSTVlanTable_Object = MibTable
stpxPVSTVlanTable = _StpxPVSTVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 2)
)
if mibBuilder.loadTexts:
    stpxPVSTVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxPVSTVlanTable.setDescription("A list of Virtual LAN entries containing information for Spanning Tree PVST+ protocol. An entry will exist for each VLAN existing on the device.")
_StpxPVSTVlanEntry_Object = MibTableRow
stpxPVSTVlanEntry = _StpxPVSTVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 2, 1)
)
stpxPVSTVlanEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanIndex"),
)
if mibBuilder.loadTexts:
    stpxPVSTVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxPVSTVlanEntry.setDescription("An entry containing Spanning Tree PVST+ Protocol information for a particular Virtual LAN.")
_StpxPVSTVlanIndex_Type = VlanIndex
_StpxPVSTVlanIndex_Object = MibTableColumn
stpxPVSTVlanIndex = _StpxPVSTVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 2, 1, 1),
    _StpxPVSTVlanIndex_Type()
)
stpxPVSTVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxPVSTVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxPVSTVlanIndex.setDescription("An index value that uniquely identifies the Virtual LAN associated with this information.")


class _StpxPVSTVlanEnable_Type(Integer32):
    """Custom type stpxPVSTVlanEnable based on Integer32"""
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
        *(("enabled", 1),
          ("disabled", 2),
          ("notApplicable", 3))
    )


_StpxPVSTVlanEnable_Type.__name__ = "Integer32"
_StpxPVSTVlanEnable_Object = MibTableColumn
stpxPVSTVlanEnable = _StpxPVSTVlanEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 2, 2, 1, 2),
    _StpxPVSTVlanEnable_Type()
)
stpxPVSTVlanEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxPVSTVlanEnable.setStatus("current")
if mibBuilder.loadTexts:
    stpxPVSTVlanEnable.setDescription("Indicates whether Spanning Tree PVST+ Protocol is enabled for this Virtual LAN. If Spanning Tree PVST+ Protocol is not supported on this VLAN, then notApplicable(3) will be returned while retrieving the object value for this VLAN. If the device only supports a single global Spanning Tree PVST+ Protocol enable/disable for all the existing VLANs, then the object value assigned to this VLAN will be applied to the object values of all the instances in this table which do not have the value of notApplicable(3). If the value of stpxSpanningTreeType is neither pvstPlus(1) nor rapidPvstPlus(5), then the value of stpxPVSTVlanEnable for this VLAN can not be changed.")
_StpxInconsistencyObjects_ObjectIdentity = ObjectIdentity
stpxInconsistencyObjects = _StpxInconsistencyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3)
)
_StpxInconsistencyTable_Object = MibTable
stpxInconsistencyTable = _StpxInconsistencyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 1)
)
if mibBuilder.loadTexts:
    stpxInconsistencyTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxInconsistencyTable.setDescription("A table containing a list of the ports for which a particular VLAN's Spanning Tree has been found to have an inconsistency. Two types of inconsistency are discovered: 1) an inconsistency where two different port types have been plugged together; and 2) an inconsistency where different switches have different PVIDs for the same link.")
_StpxInconsistencyEntry_Object = MibTableRow
stpxInconsistencyEntry = _StpxInconsistencyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 1, 1)
)
stpxInconsistencyEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxVlanIndex"),
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxPortIndex"),
)
if mibBuilder.loadTexts:
    stpxInconsistencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxInconsistencyEntry.setDescription("A VLAN on a particular port for which a Spanning Tree inconsistency is currently in effect.")
_StpxVlanIndex_Type = VlanIndex
_StpxVlanIndex_Object = MibTableColumn
stpxVlanIndex = _StpxVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 1, 1, 1),
    _StpxVlanIndex_Type()
)
stpxVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxVlanIndex.setDescription("The VLAN id of the VLAN.")


class _StpxPortIndex_Type(Integer32):
    """Custom type stpxPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxPortIndex_Type.__name__ = "Integer32"
_StpxPortIndex_Object = MibTableColumn
stpxPortIndex = _StpxPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 1, 1, 2),
    _StpxPortIndex_Type()
)
stpxPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxInconsistentState_Type(Bits):
    """Custom type stpxInconsistentState based on Bits"""
    namedValues = NamedValues(
        *(("typeInconsistent", 0),
          ("pvidInconsistent", 1))
    )

_StpxInconsistentState_Type.__name__ = "Bits"
_StpxInconsistentState_Object = MibTableColumn
stpxInconsistentState = _StpxInconsistentState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 1, 1, 3),
    _StpxInconsistentState_Type()
)
stpxInconsistentState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxInconsistentState.setStatus("current")
if mibBuilder.loadTexts:
    stpxInconsistentState.setReference("dot1dStpPortState is defined in RFC-1493.")
if mibBuilder.loadTexts:
    stpxInconsistentState.setDescription("The types of inconsistency which have been discovered on this port for this VLAN's Spanning Tree. When this object exists, the value of the corresponding instance of the Bridge MIB's dot1dStpPortState object will be 'broken(6)'.")
_StpxMstInconsistencyTable_Object = MibTable
stpxMstInconsistencyTable = _StpxMstInconsistencyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 2)
)
if mibBuilder.loadTexts:
    stpxMstInconsistencyTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxMstInconsistencyTable.setDescription("The table that contains a list of the bridge ports for which a particular spanning tree instance has been found to have an inconsistency. The agent creates a new entry in this table whenever it detects a new inconsistency, and deletes entries when the inconsistency is no longer present. Two types of inconsistencies are discovered: (1) the inconsistency when two different port types have been plugged together. (2) the inconsistency when different switches have different PVIDs for the same link.")
_StpxMstInconsistencyEntry_Object = MibTableRow
stpxMstInconsistencyEntry = _StpxMstInconsistencyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 2, 1)
)
stpxMstInconsistencyEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxMstInconsistencyIndex"),
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxMstInconsistencyPortIndex"),
)
if mibBuilder.loadTexts:
    stpxMstInconsistencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxMstInconsistencyEntry.setDescription("The instance of a particular port for which the spanning tree inconsistency is currently in effect.")


class _StpxMstInconsistencyIndex_Type(Integer32):
    """Custom type stpxMstInconsistencyIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_StpxMstInconsistencyIndex_Type.__name__ = "Integer32"
_StpxMstInconsistencyIndex_Object = MibTableColumn
stpxMstInconsistencyIndex = _StpxMstInconsistencyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 2, 1, 1),
    _StpxMstInconsistencyIndex_Type()
)
stpxMstInconsistencyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxMstInconsistencyIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxMstInconsistencyIndex.setDescription("The Spanning Tree Instance ID, such as the MST instance.")


class _StpxMstInconsistencyPortIndex_Type(Integer32):
    """Custom type stpxMstInconsistencyPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxMstInconsistencyPortIndex_Type.__name__ = "Integer32"
_StpxMstInconsistencyPortIndex_Object = MibTableColumn
stpxMstInconsistencyPortIndex = _StpxMstInconsistencyPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 2, 1, 2),
    _StpxMstInconsistencyPortIndex_Type()
)
stpxMstInconsistencyPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxMstInconsistencyPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxMstInconsistencyPortIndex.setDescription("The value of dotdBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxMstInconsistencyState_Type(Bits):
    """Custom type stpxMstInconsistencyState based on Bits"""
    namedValues = NamedValues(
        *(("typeInconsistent", 0),
          ("pvidInconsistent", 1))
    )

_StpxMstInconsistencyState_Type.__name__ = "Bits"
_StpxMstInconsistencyState_Object = MibTableColumn
stpxMstInconsistencyState = _StpxMstInconsistencyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 3, 2, 1, 3),
    _StpxMstInconsistencyState_Type()
)
stpxMstInconsistencyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMstInconsistencyState.setStatus("current")
if mibBuilder.loadTexts:
    stpxMstInconsistencyState.setReference("dot1dStpPortState is defined in RFC-1493.")
if mibBuilder.loadTexts:
    stpxMstInconsistencyState.setDescription("The type of inconsistency which has been discovered on this port for this Spanning Tree. When this object exists, the value of the corresponding instance of the Bridge MIB's dot1dStpPortState object will be 'broken(6)'.")
_StpxBackboneFastObjects_ObjectIdentity = ObjectIdentity
stpxBackboneFastObjects = _StpxBackboneFastObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 4)
)
_StpxBackboneFastEnabled_Type = TruthValue
_StpxBackboneFastEnabled_Object = MibScalar
stpxBackboneFastEnabled = _StpxBackboneFastEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 4, 1),
    _StpxBackboneFastEnabled_Type()
)
stpxBackboneFastEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxBackboneFastEnabled.setStatus("current")
if mibBuilder.loadTexts:
    stpxBackboneFastEnabled.setDescription("An indication of whether the BackboneFast capability is administratively enabled on the device.")
_StpxBackboneFastInInferiorBPDUs_Type = Counter32
_StpxBackboneFastInInferiorBPDUs_Object = MibScalar
stpxBackboneFastInInferiorBPDUs = _StpxBackboneFastInInferiorBPDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 4, 2),
    _StpxBackboneFastInInferiorBPDUs_Type()
)
stpxBackboneFastInInferiorBPDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxBackboneFastInInferiorBPDUs.setStatus("current")
if mibBuilder.loadTexts:
    stpxBackboneFastInInferiorBPDUs.setDescription("The number of inferior BPDUs received by the switch since the stpxBackboneFastOperEnabled has become true(1). If the value of stpxBackboneFastOperEnabled is false(2), then this mib object will have a value of 0.")
_StpxBackboneFastInRLQRequestPDUs_Type = Counter32
_StpxBackboneFastInRLQRequestPDUs_Object = MibScalar
stpxBackboneFastInRLQRequestPDUs = _StpxBackboneFastInRLQRequestPDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 4, 3),
    _StpxBackboneFastInRLQRequestPDUs_Type()
)
stpxBackboneFastInRLQRequestPDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxBackboneFastInRLQRequestPDUs.setStatus("current")
if mibBuilder.loadTexts:
    stpxBackboneFastInRLQRequestPDUs.setDescription("The number of Root Link Query request PDUs received by the switch since the stpxBackboneFastOperEnabled has become true(1). If the value of stpxBackboneFastOperEnabled is false(2), then this mib object will have a value of 0.")
_StpxBackboneFastInRLQResponsePDUs_Type = Counter32
_StpxBackboneFastInRLQResponsePDUs_Object = MibScalar
stpxBackboneFastInRLQResponsePDUs = _StpxBackboneFastInRLQResponsePDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 4, 4),
    _StpxBackboneFastInRLQResponsePDUs_Type()
)
stpxBackboneFastInRLQResponsePDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxBackboneFastInRLQResponsePDUs.setStatus("current")
if mibBuilder.loadTexts:
    stpxBackboneFastInRLQResponsePDUs.setDescription("The number of Root Link Query response PDUs received by the switch since the stpxBackboneFastOperEnabled has become true(1). If the value of stpxBackboneFastOperEnabled is false(2), then this mib object will have a value of 0.")
_StpxBackboneFastOutRLQRequestPDUs_Type = Counter32
_StpxBackboneFastOutRLQRequestPDUs_Object = MibScalar
stpxBackboneFastOutRLQRequestPDUs = _StpxBackboneFastOutRLQRequestPDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 4, 5),
    _StpxBackboneFastOutRLQRequestPDUs_Type()
)
stpxBackboneFastOutRLQRequestPDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxBackboneFastOutRLQRequestPDUs.setStatus("current")
if mibBuilder.loadTexts:
    stpxBackboneFastOutRLQRequestPDUs.setDescription("The number of Root Link Query request PDUs transmitted by the switch since the stpxBackboneFastOperEnabled has become true(1). If the value of stpxBackboneFastOperEnabled is false(2), then this mib object will have a value of 0.")
_StpxBackboneFastOutRLQResponsePDUs_Type = Counter32
_StpxBackboneFastOutRLQResponsePDUs_Object = MibScalar
stpxBackboneFastOutRLQResponsePDUs = _StpxBackboneFastOutRLQResponsePDUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 4, 6),
    _StpxBackboneFastOutRLQResponsePDUs_Type()
)
stpxBackboneFastOutRLQResponsePDUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxBackboneFastOutRLQResponsePDUs.setStatus("current")
if mibBuilder.loadTexts:
    stpxBackboneFastOutRLQResponsePDUs.setDescription("The number of Root Link Query response PDUs transmitted by the switch since the stpxBackboneFastOperEnabled has become true(1). If the value of stpxBackboneFastOperEnabled is false(2), then this mib object will have a value of 0.")
_StpxBackboneFastOperEnabled_Type = TruthValue
_StpxBackboneFastOperEnabled_Object = MibScalar
stpxBackboneFastOperEnabled = _StpxBackboneFastOperEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 4, 7),
    _StpxBackboneFastOperEnabled_Type()
)
stpxBackboneFastOperEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxBackboneFastOperEnabled.setStatus("current")
if mibBuilder.loadTexts:
    stpxBackboneFastOperEnabled.setDescription("An indication of whether the BackboneFast capability is operationally enabled on the device.")
_StpxRootGuardObjects_ObjectIdentity = ObjectIdentity
stpxRootGuardObjects = _StpxRootGuardObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5)
)
_StpxRootGuardConfigTable_Object = MibTable
stpxRootGuardConfigTable = _StpxRootGuardConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5, 1)
)
if mibBuilder.loadTexts:
    stpxRootGuardConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootGuardConfigTable.setDescription("A table containing a list of the bridge ports for which Spanning Tree RootGuard capability can be configured.")
_StpxRootGuardConfigEntry_Object = MibTableRow
stpxRootGuardConfigEntry = _StpxRootGuardConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5, 1, 1)
)
stpxRootGuardConfigEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardConfigPortIndex"),
)
if mibBuilder.loadTexts:
    stpxRootGuardConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootGuardConfigEntry.setDescription("A bridge port for which Spanning Tree RootGuard capability can be configured.")


class _StpxRootGuardConfigPortIndex_Type(Integer32):
    """Custom type stpxRootGuardConfigPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxRootGuardConfigPortIndex_Type.__name__ = "Integer32"
_StpxRootGuardConfigPortIndex_Object = MibTableColumn
stpxRootGuardConfigPortIndex = _StpxRootGuardConfigPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5, 1, 1, 1),
    _StpxRootGuardConfigPortIndex_Type()
)
stpxRootGuardConfigPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxRootGuardConfigPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootGuardConfigPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxRootGuardConfigPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxRootGuardConfigEnabled_Type(TruthValue):
    """Custom type stpxRootGuardConfigEnabled based on TruthValue"""
    defaultValue = 2


_StpxRootGuardConfigEnabled_Type.__name__ = "TruthValue"
_StpxRootGuardConfigEnabled_Object = MibTableColumn
stpxRootGuardConfigEnabled = _StpxRootGuardConfigEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5, 1, 1, 2),
    _StpxRootGuardConfigEnabled_Type()
)
stpxRootGuardConfigEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxRootGuardConfigEnabled.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootGuardConfigEnabled.setDescription("An indication of whether the RootGuard capability is enabled on this port or not. This configuration will be applied to all Spanning Tree instances in which this port exists.")
_StpxRootInconsistencyTable_Object = MibTable
stpxRootInconsistencyTable = _StpxRootInconsistencyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5, 2)
)
if mibBuilder.loadTexts:
    stpxRootInconsistencyTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootInconsistencyTable.setDescription("A table containing a list of the bridge ports for which a particular Spanning Tree instance has been found to have an root-inconsistency. The agent creates a new entry in this table whenever it detects a new root-inconsistency, and deletes entries when/soon after the inconsistency is no longer present.")
_StpxRootInconsistencyEntry_Object = MibTableRow
stpxRootInconsistencyEntry = _StpxRootInconsistencyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5, 2, 1)
)
stpxRootInconsistencyEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyIndex"),
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyPortIndex"),
)
if mibBuilder.loadTexts:
    stpxRootInconsistencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootInconsistencyEntry.setDescription("A Spanning Tree instance on a particular port for which a Spanning Tree root-inconsistency is currently in effect.")


class _StpxRootInconsistencyIndex_Type(Integer32):
    """Custom type stpxRootInconsistencyIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_StpxRootInconsistencyIndex_Type.__name__ = "Integer32"
_StpxRootInconsistencyIndex_Object = MibTableColumn
stpxRootInconsistencyIndex = _StpxRootInconsistencyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5, 2, 1, 1),
    _StpxRootInconsistencyIndex_Type()
)
stpxRootInconsistencyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxRootInconsistencyIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootInconsistencyIndex.setDescription("The Spanning Tree instance id, such as the VLAN id of the VLAN if the object value of stpxSpanningTreeType is pvstPlus(1) or rapidPvstPlus(5).")


class _StpxRootInconsistencyPortIndex_Type(Integer32):
    """Custom type stpxRootInconsistencyPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxRootInconsistencyPortIndex_Type.__name__ = "Integer32"
_StpxRootInconsistencyPortIndex_Object = MibTableColumn
stpxRootInconsistencyPortIndex = _StpxRootInconsistencyPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5, 2, 1, 2),
    _StpxRootInconsistencyPortIndex_Type()
)
stpxRootInconsistencyPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxRootInconsistencyPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootInconsistencyPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxRootInconsistencyPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")
_StpxRootInconsistencyState_Type = TruthValue
_StpxRootInconsistencyState_Object = MibTableColumn
stpxRootInconsistencyState = _StpxRootInconsistencyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 5, 2, 1, 3),
    _StpxRootInconsistencyState_Type()
)
stpxRootInconsistencyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxRootInconsistencyState.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootInconsistencyState.setDescription("Indicates whether the port on a particular Spanning Tree instance is currently in root-inconsistent state or not.")
_StpxSpanningTreeObjects_ObjectIdentity = ObjectIdentity
stpxSpanningTreeObjects = _StpxSpanningTreeObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6)
)


class _StpxSpanningTreeType_Type(Integer32):
    """Custom type stpxSpanningTreeType based on Integer32"""
    defaultValue = 1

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
        *(("pvstPlus", 1),
          ("mistp", 2),
          ("mistpPvstPlus", 3),
          ("mst", 4),
          ("rapidPvstPlus", 5))
    )


_StpxSpanningTreeType_Type.__name__ = "Integer32"
_StpxSpanningTreeType_Object = MibScalar
stpxSpanningTreeType = _StpxSpanningTreeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6, 1),
    _StpxSpanningTreeType_Type()
)
stpxSpanningTreeType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxSpanningTreeType.setStatus("current")
if mibBuilder.loadTexts:
    stpxSpanningTreeType.setDescription("The actual mode of spanning tree protocol runs on the device. It can be one of the following: pvstPlus -- PVST+ (Per VLAN Spanning Tree+ Protocol). mistp -- MISTP (Multi Instance Spanning Tree Protocol). mistpPvstPlus -- MISTP with the tunneling scheme enabled for PVST+. mst -- IEEE 802.1s Multiple Spanning Tree (MST) with IEEE 802.1w Rapid Spanning Tree Protocol (RSTP). rapidPvstPlus -- IEEE 802.1w Rapid Spanning Tree Protocol (RSTP) for all vlans in PVST+. When the value of this MIB object gets changed, the network connectivity would be affected and the connectivity to this device would also be lost temporarily.")


class _StpxSpanningTreePathCostMode_Type(Integer32):
    """Custom type stpxSpanningTreePathCostMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("short", 1),
          ("long", 2))
    )


_StpxSpanningTreePathCostMode_Type.__name__ = "Integer32"
_StpxSpanningTreePathCostMode_Object = MibScalar
stpxSpanningTreePathCostMode = _StpxSpanningTreePathCostMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6, 2),
    _StpxSpanningTreePathCostMode_Type()
)
stpxSpanningTreePathCostMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxSpanningTreePathCostMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxSpanningTreePathCostMode.setDescription("Indicates the administrative spanning tree path cost mode configured on device.")
_StpxLongStpPortPathCostTable_Object = MibTable
stpxLongStpPortPathCostTable = _StpxLongStpPortPathCostTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6, 3)
)
if mibBuilder.loadTexts:
    stpxLongStpPortPathCostTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxLongStpPortPathCostTable.setDescription("A table containing the spanning tree port path cost configuration when stpxSpanningTreePathCostOperMode is long(2). If the value of stpxSpanningTreePathCostOperMode is short(1), this table is not instantiated.")
_StpxLongStpPortPathCostEntry_Object = MibTableRow
stpxLongStpPortPathCostEntry = _StpxLongStpPortPathCostEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6, 3, 1)
)
if mibBuilder.loadTexts:
    stpxLongStpPortPathCostEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxLongStpPortPathCostEntry.setDescription("A conceptual row containing the spanning tree port path cost configuration.")
_StpxLongStpPortPathCost_Type = Unsigned32
_StpxLongStpPortPathCost_Object = MibTableColumn
stpxLongStpPortPathCost = _StpxLongStpPortPathCost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6, 3, 1, 1),
    _StpxLongStpPortPathCost_Type()
)
stpxLongStpPortPathCost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxLongStpPortPathCost.setStatus("current")
if mibBuilder.loadTexts:
    stpxLongStpPortPathCost.setDescription("The contribution of this port to the path cost (in 32 bits value) of paths towards the spanning tree root which include this port. This object is used to configure the spanning tree port path cost in 32 bits value range when the stpxSpanningTreePathCostOperMode is long(2). If the stpxSpanningTreePathCostOperMode is short(1), this MIB object is not instantiated.")
_StpxExtendedSysIDAdminEnabled_Type = TruthValue
_StpxExtendedSysIDAdminEnabled_Object = MibScalar
stpxExtendedSysIDAdminEnabled = _StpxExtendedSysIDAdminEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6, 4),
    _StpxExtendedSysIDAdminEnabled_Type()
)
stpxExtendedSysIDAdminEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxExtendedSysIDAdminEnabled.setStatus("current")
if mibBuilder.loadTexts:
    stpxExtendedSysIDAdminEnabled.setReference("IEEE 802.1t.")
if mibBuilder.loadTexts:
    stpxExtendedSysIDAdminEnabled.setDescription("Indicates whether Extended System ID feature is administratively enabled on the device or not.")
_StpxExtendedSysIDOperEnabled_Type = TruthValue
_StpxExtendedSysIDOperEnabled_Object = MibScalar
stpxExtendedSysIDOperEnabled = _StpxExtendedSysIDOperEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6, 5),
    _StpxExtendedSysIDOperEnabled_Type()
)
stpxExtendedSysIDOperEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxExtendedSysIDOperEnabled.setStatus("current")
if mibBuilder.loadTexts:
    stpxExtendedSysIDOperEnabled.setReference("IEEE 802.1t.")
if mibBuilder.loadTexts:
    stpxExtendedSysIDOperEnabled.setDescription("Indicates whether Extended System ID feature is operationaly enabled on the device or not. If the value of this object is true(1), then the accepted values for dot1dStpPriority in BRIDGE-MIB should be multiples of 4096 plus bridge instance ID, such as VlanIndex. Changing this object value might cause the values of dot1dBaseBridgeAddress and dot1dStpPriority in BRIDGE-MIB to be changed also.")


class _StpxNotificationEnable_Type(Bits):
    """Custom type stpxNotificationEnable based on Bits"""
    namedValues = NamedValues(
        *(("newRoot", 0),
          ("topologyChange", 1),
          ("inconsistency", 2),
          ("rootInconsistency", 3),
          ("loopInconsistency", 4))
    )

_StpxNotificationEnable_Type.__name__ = "Bits"
_StpxNotificationEnable_Object = MibScalar
stpxNotificationEnable = _StpxNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6, 6),
    _StpxNotificationEnable_Type()
)
stpxNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    stpxNotificationEnable.setDescription("Indicates whether a specified notification is enabled or not. If a bit corresponding to a notification is set to 1, then the specified notification can be generated. newRoot -- the newRoot notification as defined in BRIDGE-MIB. topologyChange -- the topologyChange notification as defined in BRIDGE-MIB. inconsistency -- the stpxInconsistencyUpdate notification. rootInconsistency -- the stpxRootInconsistencyUpdate notification. loopInconsistency -- the stpxLoopInconsistencyUpdate notification.")


class _StpxSpanningTreePathCostOperMode_Type(Integer32):
    """Custom type stpxSpanningTreePathCostOperMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("short", 1),
          ("long", 2))
    )


_StpxSpanningTreePathCostOperMode_Type.__name__ = "Integer32"
_StpxSpanningTreePathCostOperMode_Object = MibScalar
stpxSpanningTreePathCostOperMode = _StpxSpanningTreePathCostOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 6, 7),
    _StpxSpanningTreePathCostOperMode_Type()
)
stpxSpanningTreePathCostOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSpanningTreePathCostOperMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxSpanningTreePathCostOperMode.setDescription("Indicate the operational spanning tree path cost mode on device. This mode applies to all instances of the Spanning Tree protocol running on the device. When the value of this MIB object gets changed, the path cost of all ports will be reassigned to the default path cost values based on the new spanning tree path cost mode and the ports' speed. When the value of this MIB object is long(2), the stpxLongStpPortPathCost MIB object must be used in order to retrieve/configure the spanning tree port path cost as a 32 bits value. The set operation on dot1dStpPortPathCost in BRIDGE-MIB will be rejected. While retrieving the value of dot1dStpPortPathCost, the maximum value of 65535 will be returned if the value of stpxLongStpPortPathCost for the same instance exceeds 65535. When the value of this MIB object is short(1), the dot1dStpPortPathCost in BRIDGE-MIB must be used.")
_StpxMISTPObjects_ObjectIdentity = ObjectIdentity
stpxMISTPObjects = _StpxMISTPObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7)
)


class _StpxMISTPInstanceNumber_Type(Integer32):
    """Custom type stpxMISTPInstanceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_StpxMISTPInstanceNumber_Type.__name__ = "Integer32"
_StpxMISTPInstanceNumber_Object = MibScalar
stpxMISTPInstanceNumber = _StpxMISTPInstanceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 1),
    _StpxMISTPInstanceNumber_Type()
)
stpxMISTPInstanceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMISTPInstanceNumber.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPInstanceNumber.setDescription("The number of MISTP instances, that are supported by the device when the value of stpxSpanningTreeType is either mistp(2) or mistpPvstPlus(3).")
_StpxMISTPInstanceTable_Object = MibTable
stpxMISTPInstanceTable = _StpxMISTPInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 2)
)
if mibBuilder.loadTexts:
    stpxMISTPInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPInstanceTable.setDescription("This table contains one entry for each instance of MISTP and it contains stpxMISTPInstanceNumber entries, numbered from 1 to stpxMISTPInstanceNumber. This table is only instantiated when the value of stpxSpanningTreeType is mistp(2) or mistpPvstPlus(3).")
_StpxMISTPInstanceEntry_Object = MibTableRow
stpxMISTPInstanceEntry = _StpxMISTPInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 2, 1)
)
stpxMISTPInstanceEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxMISTPInstanceIndex"),
)
if mibBuilder.loadTexts:
    stpxMISTPInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPInstanceEntry.setDescription("A conceptual row containing the status of the MISTP instance.")


class _StpxMISTPInstanceIndex_Type(Integer32):
    """Custom type stpxMISTPInstanceIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_StpxMISTPInstanceIndex_Type.__name__ = "Integer32"
_StpxMISTPInstanceIndex_Object = MibTableColumn
stpxMISTPInstanceIndex = _StpxMISTPInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 2, 1, 1),
    _StpxMISTPInstanceIndex_Type()
)
stpxMISTPInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxMISTPInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPInstanceIndex.setDescription("An arbitrary integer within the range from 1 to the value of stpxMISTPInstanceNumber that uniquely identifies an instance.")


class _StpxMISTPInstanceEnable_Type(TruthValue):
    """Custom type stpxMISTPInstanceEnable based on TruthValue"""
    defaultValue = 1


_StpxMISTPInstanceEnable_Type.__name__ = "TruthValue"
_StpxMISTPInstanceEnable_Object = MibTableColumn
stpxMISTPInstanceEnable = _StpxMISTPInstanceEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 2, 1, 2),
    _StpxMISTPInstanceEnable_Type()
)
stpxMISTPInstanceEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMISTPInstanceEnable.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPInstanceEnable.setDescription("This object indicates whether the MISTP protocol is currently enabled on the MISTP instance. If this object is set to 'true' - the MISTP protocol will run on this instance. 'false' - the MISTP protocol will stop running on this instance.")


class _StpxMISTPInstanceVlansMapped_Type(OctetString):
    """Custom type stpxMISTPInstanceVlansMapped based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMISTPInstanceVlansMapped_Type.__name__ = "OctetString"
_StpxMISTPInstanceVlansMapped_Object = MibTableColumn
stpxMISTPInstanceVlansMapped = _StpxMISTPInstanceVlansMapped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 2, 1, 3),
    _StpxMISTPInstanceVlansMapped_Type()
)
stpxMISTPInstanceVlansMapped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMISTPInstanceVlansMapped.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPInstanceVlansMapped.setDescription("A string of octets containing one bit per VLAN. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MISTP instance, then the bit corresponding to that VLAN is set to '1'.")


class _StpxMISTPInstanceVlansMapped2k_Type(OctetString):
    """Custom type stpxMISTPInstanceVlansMapped2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMISTPInstanceVlansMapped2k_Type.__name__ = "OctetString"
_StpxMISTPInstanceVlansMapped2k_Object = MibTableColumn
stpxMISTPInstanceVlansMapped2k = _StpxMISTPInstanceVlansMapped2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 2, 1, 4),
    _StpxMISTPInstanceVlansMapped2k_Type()
)
stpxMISTPInstanceVlansMapped2k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMISTPInstanceVlansMapped2k.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPInstanceVlansMapped2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 1024 through 2047. The first octet corresponds to VLANs with VlanIndex values of 1024 through 1031; the second octet to VLANs 1032 through 1039; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MISTP instance, then the bit corresponding to that VLAN is set to '1'. This object is only instantiated on devices with support for VlanIndex up to 4095.")


class _StpxMISTPInstanceVlansMapped3k_Type(OctetString):
    """Custom type stpxMISTPInstanceVlansMapped3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMISTPInstanceVlansMapped3k_Type.__name__ = "OctetString"
_StpxMISTPInstanceVlansMapped3k_Object = MibTableColumn
stpxMISTPInstanceVlansMapped3k = _StpxMISTPInstanceVlansMapped3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 2, 1, 5),
    _StpxMISTPInstanceVlansMapped3k_Type()
)
stpxMISTPInstanceVlansMapped3k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMISTPInstanceVlansMapped3k.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPInstanceVlansMapped3k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 3071. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MISTP instance, then the bit corresponding to that VLAN is set to '1'. This object is only instantiated on devices with support for VlanIndex up to 4095.")


class _StpxMISTPInstanceVlansMapped4k_Type(OctetString):
    """Custom type stpxMISTPInstanceVlansMapped4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMISTPInstanceVlansMapped4k_Type.__name__ = "OctetString"
_StpxMISTPInstanceVlansMapped4k_Object = MibTableColumn
stpxMISTPInstanceVlansMapped4k = _StpxMISTPInstanceVlansMapped4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 2, 1, 6),
    _StpxMISTPInstanceVlansMapped4k_Type()
)
stpxMISTPInstanceVlansMapped4k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMISTPInstanceVlansMapped4k.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPInstanceVlansMapped4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 3072 through 4095. The first octet corresponds to VLANs with VlanIndex values of 3072 through 3079; the second octet to VLANs 3080 through 3087; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MISTP instance, then the bit corresponding to that VLAN is set to '1'. This object is only instantiated on devices with support for VlanIndex up to 4095.")
_StpxVlanMISTPInstMapTable_Object = MibTable
stpxVlanMISTPInstMapTable = _StpxVlanMISTPInstMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 3)
)
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapTable.setDescription("A table containing the MISTP Instance Index of the VLANs for a particular management domain. This table is only instantiated when the value of stpxSpanningTreeType is mistp(2) or mistpPvstPlus(3).")
_StpxVlanMISTPInstMapEntry_Object = MibTableRow
stpxVlanMISTPInstMapEntry = _StpxVlanMISTPInstMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 3, 1)
)
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapEntry.setDescription("A conceptual row containing the MISTP Instance Index of the VLAN for a particular management domain.")


class _StpxVlanMISTPInstMapInstIndex_Type(Integer32):
    """Custom type stpxVlanMISTPInstMapInstIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_StpxVlanMISTPInstMapInstIndex_Type.__name__ = "Integer32"
_StpxVlanMISTPInstMapInstIndex_Object = MibTableColumn
stpxVlanMISTPInstMapInstIndex = _StpxVlanMISTPInstMapInstIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 3, 1, 1),
    _StpxVlanMISTPInstMapInstIndex_Type()
)
stpxVlanMISTPInstMapInstIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapInstIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapInstIndex.setDescription("The MISTP instance, to which the corresponding vlan is mapped. If this value of this mib object is 0, the corresponding vlan is not configured to be mapped to any MISTP instance and all the ports under this VLAN remain in blocking state.")
_StpxVlanMISTPInstMapEditTable_Object = MibTable
stpxVlanMISTPInstMapEditTable = _StpxVlanMISTPInstMapEditTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 4)
)
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapEditTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapEditTable.setDescription("A table containing the MISTP related information for the VLANs in the Edit Buffers for a particular management domain. This table is only instantiated when when the value of stpxSpanningTreeType is mistp(2) or mistpPvstPlus(3).")
_StpxVlanMISTPInstMapEditEntry_Object = MibTableRow
stpxVlanMISTPInstMapEditEntry = _StpxVlanMISTPInstMapEditEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 4, 1)
)
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapEditEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapEditEntry.setDescription("Information about one VLAN mapping to one instance in the Edit Buffer for a particular management domain.")


class _StpxVlanMISTPInstMapEditInstIndex_Type(Integer32):
    """Custom type stpxVlanMISTPInstMapEditInstIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_StpxVlanMISTPInstMapEditInstIndex_Type.__name__ = "Integer32"
_StpxVlanMISTPInstMapEditInstIndex_Object = MibTableColumn
stpxVlanMISTPInstMapEditInstIndex = _StpxVlanMISTPInstMapEditInstIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 4, 1, 1),
    _StpxVlanMISTPInstMapEditInstIndex_Type()
)
stpxVlanMISTPInstMapEditInstIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapEditInstIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxVlanMISTPInstMapEditInstIndex.setDescription("The MISTP instance, to which the corresponding vlan would be mapped. The value of this mib object is from 0 to the value of stpxMISTPInstanceNumber. If setting the value of this object to 0, the corresponding vlan will not be mapped to a MISTP instance and all the ports under this VLAN will be moved into the blocking state.")
_StpxPreferredMISTPInstancesTable_Object = MibTable
stpxPreferredMISTPInstancesTable = _StpxPreferredMISTPInstancesTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 5)
)
if mibBuilder.loadTexts:
    stpxPreferredMISTPInstancesTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredMISTPInstancesTable.setDescription("The table containing indications of which MISTP instances are preferred on which trunk ports. The preferred MISTP instances on a trunk port have a lower Path Cost value compared with the MISTP instances on the trunk not in the preferred list. This table is only instantiated when the value of stpxSpanningTreeType is mistp(2) or mistpPvstPlus(3).")
_StpxPreferredMISTPInstancesEntry_Object = MibTableRow
stpxPreferredMISTPInstancesEntry = _StpxPreferredMISTPInstancesEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 5, 1)
)
if mibBuilder.loadTexts:
    stpxPreferredMISTPInstancesEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredMISTPInstancesEntry.setDescription("An entry indicating which MISTP instances are preferred on a specific trunk port.")


class _StpxPreferredMISTPInstancesMap_Type(OctetString):
    """Custom type stpxPreferredMISTPInstancesMap based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_StpxPreferredMISTPInstancesMap_Type.__name__ = "OctetString"
_StpxPreferredMISTPInstancesMap_Object = MibTableColumn
stpxPreferredMISTPInstancesMap = _StpxPreferredMISTPInstancesMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 7, 5, 1, 1),
    _StpxPreferredMISTPInstancesMap_Type()
)
stpxPreferredMISTPInstancesMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxPreferredMISTPInstancesMap.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredMISTPInstancesMap.setDescription("A string of octets containing one bit per MISTP instances in the management domain on this trunk port. The first octet corresponds to MISTP instances with InstIndex values of 1 through 8; the second octet to MISTP instances 9 through 16; etc. The most significant bit of each octet corresponds to the lowest value instanceIndex in that octet. The number of bits for this mib object will be determined by the value of stpxMISTPInstanceNumber. For each instance, if it is preferred on this trunk port, then the bit corresponding to that instance is set to '1'. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single instance on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")
_StpxLoopGuardObjects_ObjectIdentity = ObjectIdentity
stpxLoopGuardObjects = _StpxLoopGuardObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8)
)
_StpxLoopGuardConfigTable_Object = MibTable
stpxLoopGuardConfigTable = _StpxLoopGuardConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 1)
)
if mibBuilder.loadTexts:
    stpxLoopGuardConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopGuardConfigTable.setDescription("A table containing a list of the bridge ports for which Spanning Tree LoopGuard capability can be configured.")
_StpxLoopGuardConfigEntry_Object = MibTableRow
stpxLoopGuardConfigEntry = _StpxLoopGuardConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 1, 1)
)
stpxLoopGuardConfigEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardConfigPortIndex"),
)
if mibBuilder.loadTexts:
    stpxLoopGuardConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopGuardConfigEntry.setDescription("A bridge port for which Spanning Tree LoopGuard capability can be configured.")


class _StpxLoopGuardConfigPortIndex_Type(Integer32):
    """Custom type stpxLoopGuardConfigPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxLoopGuardConfigPortIndex_Type.__name__ = "Integer32"
_StpxLoopGuardConfigPortIndex_Object = MibTableColumn
stpxLoopGuardConfigPortIndex = _StpxLoopGuardConfigPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 1, 1, 1),
    _StpxLoopGuardConfigPortIndex_Type()
)
stpxLoopGuardConfigPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxLoopGuardConfigPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopGuardConfigPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxLoopGuardConfigPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxLoopGuardConfigEnabled_Type(TruthValue):
    """Custom type stpxLoopGuardConfigEnabled based on TruthValue"""
    defaultValue = 2


_StpxLoopGuardConfigEnabled_Type.__name__ = "TruthValue"
_StpxLoopGuardConfigEnabled_Object = MibTableColumn
stpxLoopGuardConfigEnabled = _StpxLoopGuardConfigEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 1, 1, 2),
    _StpxLoopGuardConfigEnabled_Type()
)
stpxLoopGuardConfigEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxLoopGuardConfigEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxLoopGuardConfigEnabled.setDescription("An indication of whether the LoopGuard capability is enabled on this port or not. This configuration will be applied to all the Spanning Tree instances in which this port exists. In order to support additional Loop Guard config mode (default) as defined in stpxLoopGuardConfigMode other than enable (true(1)) or disable (false(2)) as defined in this object, stpxLoopGuardConfigMode object needs to be used. When the stpxLoopGuardConfigMode object has the value of enable(1), the value of stpxLoopGuardConfigEnabled for the same instance will be true(1). When the stpxLoopGuardConfigMode object has the value of disable(2), the value of stpxLoopGuardConfigEnabled for the same instance will be false(2). When the stpxLoopGuardConfigMode object has the value of default(3), the value of stpxLoopGuardConfigEnabled for the same instance will depend on the object value of stpxLoopGuardGlobalDefaultMode.")


class _StpxLoopGuardConfigMode_Type(Integer32):
    """Custom type stpxLoopGuardConfigMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2),
          ("default", 3))
    )


_StpxLoopGuardConfigMode_Type.__name__ = "Integer32"
_StpxLoopGuardConfigMode_Object = MibTableColumn
stpxLoopGuardConfigMode = _StpxLoopGuardConfigMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 1, 1, 3),
    _StpxLoopGuardConfigMode_Type()
)
stpxLoopGuardConfigMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxLoopGuardConfigMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopGuardConfigMode.setDescription("Indicates the mode of Loop Guard Feature on this port. This configuration will be applied to all the Spanning Tree instances in which this port exists. enable -- the Loop Guard feature is enabled on this port. disable -- the Loop Guard feature is disabled on this port. default -- whether the Loop Guard feature is enabled or not on this port depends on the object value of stpxLoopGuardGlobalDefaultMode.")
_StpxLoopInconsistencyTable_Object = MibTable
stpxLoopInconsistencyTable = _StpxLoopInconsistencyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 2)
)
if mibBuilder.loadTexts:
    stpxLoopInconsistencyTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopInconsistencyTable.setDescription("A table containing a list of the bridge ports for which a particular Spanning Tree instance has been found to have a loop-inconsistency. The agent creates a new entry in this table whenever it detects a new loop-inconsistency, and deletes entries when/soon after the inconsistency is no longer present.")
_StpxLoopInconsistencyEntry_Object = MibTableRow
stpxLoopInconsistencyEntry = _StpxLoopInconsistencyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 2, 1)
)
stpxLoopInconsistencyEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyIndex"),
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyPortIndex"),
)
if mibBuilder.loadTexts:
    stpxLoopInconsistencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopInconsistencyEntry.setDescription("A Spanning Tree instance on a particular port for which a Spanning Tree loop-inconsistency is currently in effect.")


class _StpxLoopInconsistencyIndex_Type(Integer32):
    """Custom type stpxLoopInconsistencyIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_StpxLoopInconsistencyIndex_Type.__name__ = "Integer32"
_StpxLoopInconsistencyIndex_Object = MibTableColumn
stpxLoopInconsistencyIndex = _StpxLoopInconsistencyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 2, 1, 1),
    _StpxLoopInconsistencyIndex_Type()
)
stpxLoopInconsistencyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxLoopInconsistencyIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopInconsistencyIndex.setDescription("The Spanning Tree instance id, such as the VLAN id of the VLAN if the object value of stpxSpanningTreeType is pvstPlus(1) or rapidPvstPlus(5).")


class _StpxLoopInconsistencyPortIndex_Type(Integer32):
    """Custom type stpxLoopInconsistencyPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxLoopInconsistencyPortIndex_Type.__name__ = "Integer32"
_StpxLoopInconsistencyPortIndex_Object = MibTableColumn
stpxLoopInconsistencyPortIndex = _StpxLoopInconsistencyPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 2, 1, 2),
    _StpxLoopInconsistencyPortIndex_Type()
)
stpxLoopInconsistencyPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxLoopInconsistencyPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopInconsistencyPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxLoopInconsistencyPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")
_StpxLoopInconsistencyState_Type = TruthValue
_StpxLoopInconsistencyState_Object = MibTableColumn
stpxLoopInconsistencyState = _StpxLoopInconsistencyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 2, 1, 3),
    _StpxLoopInconsistencyState_Type()
)
stpxLoopInconsistencyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxLoopInconsistencyState.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopInconsistencyState.setDescription("Indicates whether the port on a particular Spanning Tree instance is currently in loop-inconsistent state or not.")


class _StpxLoopGuardGlobalDefaultMode_Type(Integer32):
    """Custom type stpxLoopGuardGlobalDefaultMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_StpxLoopGuardGlobalDefaultMode_Type.__name__ = "Integer32"
_StpxLoopGuardGlobalDefaultMode_Object = MibScalar
stpxLoopGuardGlobalDefaultMode = _StpxLoopGuardGlobalDefaultMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 8, 3),
    _StpxLoopGuardGlobalDefaultMode_Type()
)
stpxLoopGuardGlobalDefaultMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxLoopGuardGlobalDefaultMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopGuardGlobalDefaultMode.setDescription("Indicates the global default config mode of LoopGuard feature on the device.")
_StpxFastStartObjects_ObjectIdentity = ObjectIdentity
stpxFastStartObjects = _StpxFastStartObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9)
)


class _StpxFastStartBpduGuardEnable_Type(TruthValue):
    """Custom type stpxFastStartBpduGuardEnable based on TruthValue"""
    defaultValue = 2


_StpxFastStartBpduGuardEnable_Type.__name__ = "TruthValue"
_StpxFastStartBpduGuardEnable_Object = MibScalar
stpxFastStartBpduGuardEnable = _StpxFastStartBpduGuardEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 1),
    _StpxFastStartBpduGuardEnable_Type()
)
stpxFastStartBpduGuardEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxFastStartBpduGuardEnable.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartBpduGuardEnable.setDescription("Indicates the global default mode of the Bpdu Guard feature on the device. On platforms that does not support per port Bpdu Guard configuration as indicated by the object stpxFastStartPortBpduGuardMode, if the value of this object is set to true(1), and the Fast Start Feature is operationally enabled on a port, then that port will be immediately disabled when the system receives a BPDU from that port.")


class _StpxFastStartBpduFilterEnable_Type(TruthValue):
    """Custom type stpxFastStartBpduFilterEnable based on TruthValue"""
    defaultValue = 2


_StpxFastStartBpduFilterEnable_Type.__name__ = "TruthValue"
_StpxFastStartBpduFilterEnable_Object = MibScalar
stpxFastStartBpduFilterEnable = _StpxFastStartBpduFilterEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 2),
    _StpxFastStartBpduFilterEnable_Type()
)
stpxFastStartBpduFilterEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxFastStartBpduFilterEnable.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartBpduFilterEnable.setDescription("Indicates the global default mode of the Bpdu Filter feature on the device. On platforms that does not support per port Bpdu Filter configuration as indicated by the object stpxFastStartPortBpduFilterMode, if the value of this object is set to true(1), and the Fast Start Feature is operationally enabled on a port, then no BPDUs will be transmitted on this port.")
_StpxFastStartPortTable_Object = MibTable
stpxFastStartPortTable = _StpxFastStartPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 3)
)
if mibBuilder.loadTexts:
    stpxFastStartPortTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartPortTable.setDescription("A table containing a list of the bridge ports for which Spanning Tree Port Fast Start can be configured.")
_StpxFastStartPortEntry_Object = MibTableRow
stpxFastStartPortEntry = _StpxFastStartPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 3, 1)
)
stpxFastStartPortEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxFastStartPortIndex"),
)
if mibBuilder.loadTexts:
    stpxFastStartPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartPortEntry.setDescription("A bridge port for which Spanning Tree Port Fast Start can be configured.")


class _StpxFastStartPortIndex_Type(Integer32):
    """Custom type stpxFastStartPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxFastStartPortIndex_Type.__name__ = "Integer32"
_StpxFastStartPortIndex_Object = MibTableColumn
stpxFastStartPortIndex = _StpxFastStartPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 3, 1, 1),
    _StpxFastStartPortIndex_Type()
)
stpxFastStartPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxFastStartPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxFastStartPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxFastStartPortEnable_Type(TruthValue):
    """Custom type stpxFastStartPortEnable based on TruthValue"""
    defaultValue = 2


_StpxFastStartPortEnable_Type.__name__ = "TruthValue"
_StpxFastStartPortEnable_Object = MibTableColumn
stpxFastStartPortEnable = _StpxFastStartPortEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 3, 1, 2),
    _StpxFastStartPortEnable_Type()
)
stpxFastStartPortEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxFastStartPortEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxFastStartPortEnable.setDescription("Indicates whether the port is operating in spantree fast start mode. A port with fast start enabled is immediately put in spanning tree forwarding state when that port is detected by the Spanning Tree, rather than starting in blocking state which is the normal operation. In order to support additional Fast Start enable mode (enableForTrunk and default) as defined in stpxFastStartPortMode other than enable (true(1)) or disable (false(2)) as defined in this object, stpxFastStartPortMode object needs to be used. When the stpxFastStartPortMode has the value of enable(1) or enableForTrunk(3), the value of stpxFastStartPortEnable for the same instance will be true(1). When the stpxFastStartPortMode has the value of disable(2), the value of stpxFastStartPortEnable for the same instance will be false(2). When the stpxFastStartPortMode has the value of default(4), the value of stpxFastStartPortEnable for the same instance depends on the object value of stpxFastStartGlobalDefaultMode.")


class _StpxFastStartPortMode_Type(Integer32):
    """Custom type stpxFastStartPortMode based on Integer32"""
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
        *(("enable", 1),
          ("disable", 2),
          ("enableForTrunk", 3),
          ("default", 4),
          ("network", 5))
    )


_StpxFastStartPortMode_Type.__name__ = "Integer32"
_StpxFastStartPortMode_Object = MibTableColumn
stpxFastStartPortMode = _StpxFastStartPortMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 3, 1, 3),
    _StpxFastStartPortMode_Type()
)
stpxFastStartPortMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxFastStartPortMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartPortMode.setDescription("Indicates the mode of Fast Start Feature on the port. A port with fast start enabled is immediately put in spanning tree forwarding state when the port is detected by the Spanning Tree, rather than starting in blocking state which is the normal operation. enable -- the fast start feature is enabled on this port but will only take effect when the object value of its vlanTrunkPortDynamicStatus as specified in CISCO-VTP-MIB is notTrunking(2). disable -- the fast start feature is disabled on this port. enableForTrunk -- the fast start feature is enabled on this port and will take effect regardless of the object value of its vlanTrunkPortDynamicStatus. default -- whether the fast start feature is enabled or not on this port depends on the object value of stpxFastStartGlobalDefaultMode. network -- the network mode is enabled on this port.")


class _StpxFastStartPortBpduGuardMode_Type(Integer32):
    """Custom type stpxFastStartPortBpduGuardMode based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2),
          ("default", 3))
    )


_StpxFastStartPortBpduGuardMode_Type.__name__ = "Integer32"
_StpxFastStartPortBpduGuardMode_Object = MibTableColumn
stpxFastStartPortBpduGuardMode = _StpxFastStartPortBpduGuardMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 3, 1, 4),
    _StpxFastStartPortBpduGuardMode_Type()
)
stpxFastStartPortBpduGuardMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxFastStartPortBpduGuardMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartPortBpduGuardMode.setDescription("Indicates the mode of Bpdu Guard Feature on the port. A port with Bpdu Guard enabled is immediately disabled when the system receives a BPDU from that port. enable -- the Bpdu Guard feature is enabled on this port. disable -- the Bpdu Guard feature is disabled on this port. default -- whether the Bpdu Guard feature is enabled or not on this port depends on the object value of stpxFastStartBpduGuardEnable. If the value of stpxFastStartBpduGuardEnable is true(1) and Fast Start feature is also enabled operationally on this port, then this port is immediately disabled when the system receives a BPDU from this port.")


class _StpxFastStartPortBpduFilterMode_Type(Integer32):
    """Custom type stpxFastStartPortBpduFilterMode based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2),
          ("default", 3))
    )


_StpxFastStartPortBpduFilterMode_Type.__name__ = "Integer32"
_StpxFastStartPortBpduFilterMode_Object = MibTableColumn
stpxFastStartPortBpduFilterMode = _StpxFastStartPortBpduFilterMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 3, 1, 5),
    _StpxFastStartPortBpduFilterMode_Type()
)
stpxFastStartPortBpduFilterMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxFastStartPortBpduFilterMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartPortBpduFilterMode.setDescription("Indicates the mode of Bpdu Filter Feature on the port. The system will not transmit BPDUs on a port with Bpdu Filter feature enabled. enable -- the Bpdu Filter feature is enabled on this port. disable -- the Bpdu Filter feature is disabled on this port. default -- whether the Bpdu Filter feature is enabled or not on this port depends on the object value of stpxFastStartBpduFilterEnable. If the value of stpxFastStartBpduFilterEnable is true(1) and Fast Start feature is also enabled operationally on this port, then no BPDUs will be transmitted on this port.")


class _StpxFastStartGlobalDefaultMode_Type(Integer32):
    """Custom type stpxFastStartGlobalDefaultMode based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2),
          ("network", 3))
    )


_StpxFastStartGlobalDefaultMode_Type.__name__ = "Integer32"
_StpxFastStartGlobalDefaultMode_Object = MibScalar
stpxFastStartGlobalDefaultMode = _StpxFastStartGlobalDefaultMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 4),
    _StpxFastStartGlobalDefaultMode_Type()
)
stpxFastStartGlobalDefaultMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxFastStartGlobalDefaultMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartGlobalDefaultMode.setDescription("Indicates the global default mode of the Fast Start feature on the device. enable -- the fast start feature is enabled and the default port mode is edge mode. disable -- the fast start feature is disabled. network -- the default port mode is network mode.")
_StpxFastStartOperModeTable_Object = MibTable
stpxFastStartOperModeTable = _StpxFastStartOperModeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 5)
)
if mibBuilder.loadTexts:
    stpxFastStartOperModeTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartOperModeTable.setDescription("A table containing a list of the bridge ports for a particular Spanning Tree Instance.")
_StpxFastStartOperModeEntry_Object = MibTableRow
stpxFastStartOperModeEntry = _StpxFastStartOperModeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 5, 1)
)
stpxFastStartOperModeEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxFastStartOperModeInstIndex"),
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxFastStartOperModePortIndex"),
)
if mibBuilder.loadTexts:
    stpxFastStartOperModeEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartOperModeEntry.setDescription("An entry with port fast start oper mode information on a bridge port for a particular Spanning Tree Instance.")


class _StpxFastStartOperModeInstIndex_Type(Integer32):
    """Custom type stpxFastStartOperModeInstIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_StpxFastStartOperModeInstIndex_Type.__name__ = "Integer32"
_StpxFastStartOperModeInstIndex_Object = MibTableColumn
stpxFastStartOperModeInstIndex = _StpxFastStartOperModeInstIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 5, 1, 1),
    _StpxFastStartOperModeInstIndex_Type()
)
stpxFastStartOperModeInstIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxFastStartOperModeInstIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartOperModeInstIndex.setDescription("The Spanning Tree instance id, such as the VLAN id of the VLAN if the object value of stpxSpanningTreeType is pvstPlus(1).")


class _StpxFastStartOperModePortIndex_Type(Integer32):
    """Custom type stpxFastStartOperModePortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxFastStartOperModePortIndex_Type.__name__ = "Integer32"
_StpxFastStartOperModePortIndex_Object = MibTableColumn
stpxFastStartOperModePortIndex = _StpxFastStartOperModePortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 5, 1, 2),
    _StpxFastStartOperModePortIndex_Type()
)
stpxFastStartOperModePortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxFastStartOperModePortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartOperModePortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxFastStartOperModePortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxFastStartOperMode_Type(Integer32):
    """Custom type stpxFastStartOperMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2),
          ("network", 3))
    )


_StpxFastStartOperMode_Type.__name__ = "Integer32"
_StpxFastStartOperMode_Object = MibTableColumn
stpxFastStartOperMode = _StpxFastStartOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 9, 5, 1, 3),
    _StpxFastStartOperMode_Type()
)
stpxFastStartOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxFastStartOperMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartOperMode.setDescription("Indicates the fast start operational status of the port on a particular Spanning Tree Instance. enable -- the fast start feature is operationally enabled on this port and the port is in edge mode. disable -- the fast start feature is operationally disabled on this port. network -- the port is in network mode.")
_StpxBpduSkewingObjects_ObjectIdentity = ObjectIdentity
stpxBpduSkewingObjects = _StpxBpduSkewingObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 10)
)


class _StpxBpduSkewingDetectionEnable_Type(TruthValue):
    """Custom type stpxBpduSkewingDetectionEnable based on TruthValue"""
    defaultValue = 2


_StpxBpduSkewingDetectionEnable_Type.__name__ = "TruthValue"
_StpxBpduSkewingDetectionEnable_Object = MibScalar
stpxBpduSkewingDetectionEnable = _StpxBpduSkewingDetectionEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 10, 1),
    _StpxBpduSkewingDetectionEnable_Type()
)
stpxBpduSkewingDetectionEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxBpduSkewingDetectionEnable.setStatus("current")
if mibBuilder.loadTexts:
    stpxBpduSkewingDetectionEnable.setDescription("Indicates whether BPDU skewing detection feature is enabled or not on the system. If this object has the value of true(1), then the system will detect whether BPDUs received by any port on any Spanning Tree instance are processed at an interval longer than the object value of dot1dStpHelloTime in the BIRDGE-MIB of the Spanning Tree instance.")
_StpxBpduSkewingTable_Object = MibTable
stpxBpduSkewingTable = _StpxBpduSkewingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 10, 2)
)
if mibBuilder.loadTexts:
    stpxBpduSkewingTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxBpduSkewingTable.setDescription("A table containing a list of the bridge ports for which a particular Spanning Tree instance has been detected to have BPDU skewing occurred since the object value of stpxBpduSkewingDetectionEnable was last changed to true(1). The agent creates a new entry in this table whenever a port in a particular Spanning Tree instance is detected to be BPDU skewed since the object value of stpxBpduSkewingDetectionEnable object is changed to true(1). The agent deletes all the entries in this table when the object value of stpxBpduSkewingDetectionEnable is changed to false(2) or the object value of stpxSpanningTreeType is changed.")
_StpxBpduSkewingEntry_Object = MibTableRow
stpxBpduSkewingEntry = _StpxBpduSkewingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 10, 2, 1)
)
stpxBpduSkewingEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingInstanceIndex"),
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingPortIndex"),
)
if mibBuilder.loadTexts:
    stpxBpduSkewingEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxBpduSkewingEntry.setDescription("A Spanning Tree instance on a particular port for which BPDU skewing has been detected.")


class _StpxBpduSkewingInstanceIndex_Type(Integer32):
    """Custom type stpxBpduSkewingInstanceIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_StpxBpduSkewingInstanceIndex_Type.__name__ = "Integer32"
_StpxBpduSkewingInstanceIndex_Object = MibTableColumn
stpxBpduSkewingInstanceIndex = _StpxBpduSkewingInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 10, 2, 1, 1),
    _StpxBpduSkewingInstanceIndex_Type()
)
stpxBpduSkewingInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxBpduSkewingInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxBpduSkewingInstanceIndex.setDescription("The Spanning Tree instance id, such as the VLAN id of the VLAN if the object value of stpxSpanningTreeType is pvstPlus(1).")


class _StpxBpduSkewingPortIndex_Type(Integer32):
    """Custom type stpxBpduSkewingPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxBpduSkewingPortIndex_Type.__name__ = "Integer32"
_StpxBpduSkewingPortIndex_Object = MibTableColumn
stpxBpduSkewingPortIndex = _StpxBpduSkewingPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 10, 2, 1, 2),
    _StpxBpduSkewingPortIndex_Type()
)
stpxBpduSkewingPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxBpduSkewingPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxBpduSkewingPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxBpduSkewingPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")
_StpxBpduSkewingLastSkewDuration_Type = Unsigned32
_StpxBpduSkewingLastSkewDuration_Object = MibTableColumn
stpxBpduSkewingLastSkewDuration = _StpxBpduSkewingLastSkewDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 10, 2, 1, 3),
    _StpxBpduSkewingLastSkewDuration_Type()
)
stpxBpduSkewingLastSkewDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxBpduSkewingLastSkewDuration.setStatus("current")
if mibBuilder.loadTexts:
    stpxBpduSkewingLastSkewDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    stpxBpduSkewingLastSkewDuration.setDescription("Indicates the skew duration in milliseconds of the last BPDU skewing detected.")
_StpxBpduSkewingWorstSkewDuration_Type = Unsigned32
_StpxBpduSkewingWorstSkewDuration_Object = MibTableColumn
stpxBpduSkewingWorstSkewDuration = _StpxBpduSkewingWorstSkewDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 10, 2, 1, 4),
    _StpxBpduSkewingWorstSkewDuration_Type()
)
stpxBpduSkewingWorstSkewDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxBpduSkewingWorstSkewDuration.setStatus("current")
if mibBuilder.loadTexts:
    stpxBpduSkewingWorstSkewDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    stpxBpduSkewingWorstSkewDuration.setDescription("Indicates the skew duration in milliseconds of the worst BPDU skewing detected.")
_StpxBpduSkewingWorstSkewTime_Type = TimeStamp
_StpxBpduSkewingWorstSkewTime_Object = MibTableColumn
stpxBpduSkewingWorstSkewTime = _StpxBpduSkewingWorstSkewTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 10, 2, 1, 5),
    _StpxBpduSkewingWorstSkewTime_Type()
)
stpxBpduSkewingWorstSkewTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxBpduSkewingWorstSkewTime.setStatus("current")
if mibBuilder.loadTexts:
    stpxBpduSkewingWorstSkewTime.setDescription("Indicates the value of sysUpTime when the worst BPDU skewing was detected.")
_StpxMSTObjects_ObjectIdentity = ObjectIdentity
stpxMSTObjects = _StpxMSTObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11)
)


class _StpxMSTMaxInstanceNumber_Type(Integer32):
    """Custom type stpxMSTMaxInstanceNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_StpxMSTMaxInstanceNumber_Type.__name__ = "Integer32"
_StpxMSTMaxInstanceNumber_Object = MibScalar
stpxMSTMaxInstanceNumber = _StpxMSTMaxInstanceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 1),
    _StpxMSTMaxInstanceNumber_Type()
)
stpxMSTMaxInstanceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTMaxInstanceNumber.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTMaxInstanceNumber.setDescription("The maximum MST (Multiple Spanning Tree) instance id, that can be supported by the device for Cisco proprietary implementation of the MST Protocol. This object is deprecated and replaced by stpxSMSTMaxInstanceID.")


class _StpxMSTRegionName_Type(DisplayString):
    """Custom type stpxMSTRegionName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_StpxMSTRegionName_Type.__name__ = "DisplayString"
_StpxMSTRegionName_Object = MibScalar
stpxMSTRegionName = _StpxMSTRegionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 2),
    _StpxMSTRegionName_Type()
)
stpxMSTRegionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTRegionName.setStatus("current")
if mibBuilder.loadTexts:
    stpxMSTRegionName.setDescription("The operational MST region name.")


class _StpxMSTRegionRevision_Type(Integer32):
    """Custom type stpxMSTRegionRevision based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxMSTRegionRevision_Type.__name__ = "Integer32"
_StpxMSTRegionRevision_Object = MibScalar
stpxMSTRegionRevision = _StpxMSTRegionRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 3),
    _StpxMSTRegionRevision_Type()
)
stpxMSTRegionRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTRegionRevision.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTRegionRevision.setDescription("The operational MST region version. This object is deprecated and replaced by stpxSMSTRegionRevision.")
_StpxMSTInstanceTable_Object = MibTable
stpxMSTInstanceTable = _StpxMSTInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 4)
)
if mibBuilder.loadTexts:
    stpxMSTInstanceTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceTable.setDescription("This table contains MST instance information with one entry for an MST instance within the range of 0 to the object value of stpxMSTMaxInstanceNumber. This table is deprecated and replaced by stpxSMSTInstanceTable.")
_StpxMSTInstanceEntry_Object = MibTableRow
stpxMSTInstanceEntry = _StpxMSTInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 4, 1)
)
stpxMSTInstanceEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceIndex"),
)
if mibBuilder.loadTexts:
    stpxMSTInstanceEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceEntry.setDescription("A conceptual row containing the MST instance information.")


class _StpxMSTInstanceIndex_Type(Integer32):
    """Custom type stpxMSTInstanceIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_StpxMSTInstanceIndex_Type.__name__ = "Integer32"
_StpxMSTInstanceIndex_Object = MibTableColumn
stpxMSTInstanceIndex = _StpxMSTInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 4, 1, 1),
    _StpxMSTInstanceIndex_Type()
)
stpxMSTInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxMSTInstanceIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceIndex.setDescription("An integer that uniquely identifies an MST instance within the range of 0 to the object value of stpxMSTMaxInstanceNumber. This object is deprecated and replaced by stpxSMSTInstanceIndex.")


class _StpxMSTInstanceVlansMapped_Type(OctetString):
    """Custom type stpxMSTInstanceVlansMapped based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMSTInstanceVlansMapped_Type.__name__ = "OctetString"
_StpxMSTInstanceVlansMapped_Object = MibTableColumn
stpxMSTInstanceVlansMapped = _StpxMSTInstanceVlansMapped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 4, 1, 2),
    _StpxMSTInstanceVlansMapped_Type()
)
stpxMSTInstanceVlansMapped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTInstanceVlansMapped.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceVlansMapped.setDescription("A string of octets containing one bit per VLAN. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. This object is deprecated and replaced by stpxSMSTInstanceVlansMapped1k2k.")


class _StpxMSTInstanceVlansMapped2k_Type(OctetString):
    """Custom type stpxMSTInstanceVlansMapped2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMSTInstanceVlansMapped2k_Type.__name__ = "OctetString"
_StpxMSTInstanceVlansMapped2k_Object = MibTableColumn
stpxMSTInstanceVlansMapped2k = _StpxMSTInstanceVlansMapped2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 4, 1, 3),
    _StpxMSTInstanceVlansMapped2k_Type()
)
stpxMSTInstanceVlansMapped2k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTInstanceVlansMapped2k.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceVlansMapped2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 1024 through 2047. The first octet corresponds to VLANs with VlanIndex values of 1024 through 1031; the second octet to VLANs 1032 through 1039; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. This object is deprecated and replaced by stpxSMSTInstanceVlansMapped1k2k.")


class _StpxMSTInstanceVlansMapped3k_Type(OctetString):
    """Custom type stpxMSTInstanceVlansMapped3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMSTInstanceVlansMapped3k_Type.__name__ = "OctetString"
_StpxMSTInstanceVlansMapped3k_Object = MibTableColumn
stpxMSTInstanceVlansMapped3k = _StpxMSTInstanceVlansMapped3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 4, 1, 4),
    _StpxMSTInstanceVlansMapped3k_Type()
)
stpxMSTInstanceVlansMapped3k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTInstanceVlansMapped3k.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceVlansMapped3k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 3071. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. This object is deprecated and replaced by stpxSMSTInstanceVlansMapped3k4k.")


class _StpxMSTInstanceVlansMapped4k_Type(OctetString):
    """Custom type stpxMSTInstanceVlansMapped4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMSTInstanceVlansMapped4k_Type.__name__ = "OctetString"
_StpxMSTInstanceVlansMapped4k_Object = MibTableColumn
stpxMSTInstanceVlansMapped4k = _StpxMSTInstanceVlansMapped4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 4, 1, 5),
    _StpxMSTInstanceVlansMapped4k_Type()
)
stpxMSTInstanceVlansMapped4k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTInstanceVlansMapped4k.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceVlansMapped4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 3072 through 4095. The first octet corresponds to VLANs with VlanIndex values of 3072 through 3079; the second octet to VLANs 3080 through 3087; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. This object is deprecated and replaced by stpxSMSTInstanceVlansMapped3k4k.")


class _StpxMSTInstanceRemainingHopCount_Type(Integer32):
    """Custom type stpxMSTInstanceRemainingHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 40),
    )


_StpxMSTInstanceRemainingHopCount_Type.__name__ = "Integer32"
_StpxMSTInstanceRemainingHopCount_Object = MibTableColumn
stpxMSTInstanceRemainingHopCount = _StpxMSTInstanceRemainingHopCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 4, 1, 6),
    _StpxMSTInstanceRemainingHopCount_Type()
)
stpxMSTInstanceRemainingHopCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTInstanceRemainingHopCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceRemainingHopCount.setDescription("The remaining hop count for this MST instance. This object will take on value of 40 if the object value of stpxSMSTInstanceRemainingHopCount is greater than 40. This object is only instantiated when the object value of stpxSpanningTreeType is mst(4). This object is deprecated and replaced by stpxSMSTInstanceRemainingHopCount.")


class _StpxMSTRegionEditBufferStatus_Type(Integer32):
    """Custom type stpxMSTRegionEditBufferStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("released", 1),
          ("acquiredBySnmp", 2),
          ("acquiredByNonSnmp", 3))
    )


_StpxMSTRegionEditBufferStatus_Type.__name__ = "Integer32"
_StpxMSTRegionEditBufferStatus_Object = MibScalar
stpxMSTRegionEditBufferStatus = _StpxMSTRegionEditBufferStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 5),
    _StpxMSTRegionEditBufferStatus_Type()
)
stpxMSTRegionEditBufferStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTRegionEditBufferStatus.setStatus("current")
if mibBuilder.loadTexts:
    stpxMSTRegionEditBufferStatus.setDescription("Indicates the current ownership status of the unique Region Config Edit Buffer. released -- the Edit Buffer can be acquired by any of the SNMP management stations. acquiredBySnmp -- the Edit Buffer is acquired by any of the SNMP management stations. acquiredByNonSnmp -- the Edit Buffer is acquired by the non-SNMP users managing the device.")


class _StpxMSTRegionEditBufferOperation_Type(Integer32):
    """Custom type stpxMSTRegionEditBufferOperation based on Integer32"""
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
        *(("other", 1),
          ("acquire", 2),
          ("releaseWithForce", 3),
          ("commit", 4),
          ("rollBack", 5))
    )


_StpxMSTRegionEditBufferOperation_Type.__name__ = "Integer32"
_StpxMSTRegionEditBufferOperation_Object = MibScalar
stpxMSTRegionEditBufferOperation = _StpxMSTRegionEditBufferOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 6),
    _StpxMSTRegionEditBufferOperation_Type()
)
stpxMSTRegionEditBufferOperation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTRegionEditBufferOperation.setStatus("current")
if mibBuilder.loadTexts:
    stpxMSTRegionEditBufferOperation.setDescription("Indicates the operation that is performed on the Region Config Edit Buffer. other -- none of the following operations. acquire -- acquire the Edit Buffer. This operation can only be performed when the object stpxMSTRegionEditBufferStatus has the value of released(1). After the successful operation of this action, the stpxMSTRegionEditBufferStatus will be changed to acquiredBySnmp(2). releaseWithForce -- release the Edit Buffer acquired by non-SNMP users with force and discard the changes in the Edit Buffer. This operation can only be performed when the object stpxMSTRegionEditBufferStatus has the value of acquiredByNonSnmp(2). commit -- commit the changes in the Edit Buffer and release the Edit Buffer. The successful operation of this action will make the changes in the Edit Buffer effective on the device. This operation can only be performed when the object stpxMSTRegionEditBufferStatus has the value of acquiredBySnmp(3). rollBack -- discard the changes in the Edit Buffer and release the Edit Buffer. This operation can only be performed when the object stpxMSTRegionEditBufferStatus has the value of acquiredBySnmp(3). This object always returns other(1) when it is read.")


class _StpxMSTRegionEditName_Type(DisplayString):
    """Custom type stpxMSTRegionEditName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_StpxMSTRegionEditName_Type.__name__ = "DisplayString"
_StpxMSTRegionEditName_Object = MibScalar
stpxMSTRegionEditName = _StpxMSTRegionEditName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 7),
    _StpxMSTRegionEditName_Type()
)
stpxMSTRegionEditName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTRegionEditName.setStatus("current")
if mibBuilder.loadTexts:
    stpxMSTRegionEditName.setDescription("The MST region name in the Edit Buffer. This object is only instantiated when the stpxMSTRegionEditBufferStatus has the value of acquiredBySnmp(2).")


class _StpxMSTRegionEditRevision_Type(Integer32):
    """Custom type stpxMSTRegionEditRevision based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxMSTRegionEditRevision_Type.__name__ = "Integer32"
_StpxMSTRegionEditRevision_Object = MibScalar
stpxMSTRegionEditRevision = _StpxMSTRegionEditRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 8),
    _StpxMSTRegionEditRevision_Type()
)
stpxMSTRegionEditRevision.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTRegionEditRevision.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTRegionEditRevision.setDescription("The MST region version in the Edit Buffer. This object is only instantiated when the stpxMSTRegionEditBufferStatus has the value of acquiredBySnmp(2). This object is deprecated and replaced by stpxSMSTRegionEditRevision.")
_StpxMSTInstanceEditTable_Object = MibTable
stpxMSTInstanceEditTable = _StpxMSTInstanceEditTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 9)
)
if mibBuilder.loadTexts:
    stpxMSTInstanceEditTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditTable.setDescription("This table contains MST instance information in the Edit Buffer with one entry for each MST instance numbered from 0 to stpxMSTMaxInstanceNumber. This table is only instantiated when the stpxMSTRegionEditBufferStatus has the value of acquiredBySnmp(2). This table is deprecated and replaced by stpxSMSTInstanceEditTable.")
_StpxMSTInstanceEditEntry_Object = MibTableRow
stpxMSTInstanceEditEntry = _StpxMSTInstanceEditEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 9, 1)
)
stpxMSTInstanceEditEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceEditIndex"),
)
if mibBuilder.loadTexts:
    stpxMSTInstanceEditEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditEntry.setDescription("A conceptual row containing MST instance information in the Edit Buffer.")


class _StpxMSTInstanceEditIndex_Type(Integer32):
    """Custom type stpxMSTInstanceEditIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_StpxMSTInstanceEditIndex_Type.__name__ = "Integer32"
_StpxMSTInstanceEditIndex_Object = MibTableColumn
stpxMSTInstanceEditIndex = _StpxMSTInstanceEditIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 9, 1, 1),
    _StpxMSTInstanceEditIndex_Type()
)
stpxMSTInstanceEditIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditIndex.setDescription("An integer that uniquely identifies an MST instance from 0 to the object value of stpxMSTMaxInstanceNumber. The instances of this table entry with stpxMSTInstanceEditIndex of zero can not be modified. This object is deprecated and replaced by stpxSMSTInstanceEditIndex.")


class _StpxMSTInstanceEditVlansMap_Type(OctetString):
    """Custom type stpxMSTInstanceEditVlansMap based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMSTInstanceEditVlansMap_Type.__name__ = "OctetString"
_StpxMSTInstanceEditVlansMap_Object = MibTableColumn
stpxMSTInstanceEditVlansMap = _StpxMSTInstanceEditVlansMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 9, 1, 2),
    _StpxMSTInstanceEditVlansMap_Type()
)
stpxMSTInstanceEditVlansMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditVlansMap.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditVlansMap.setDescription("A string of octets containing one bit per VLAN. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. Each VLAN can only be mapped to one unique MST instance in the range from 1 to stpxMSTMaxInstanceNumber. If the bit corresponding to a VLAN is changed from '1' to '0', then that VLAN will be automatically mapped to MST instance 0 by the device. This object is deprecated and replaced by stpxSMSTInstanceEditVlansMap1k2k.")


class _StpxMSTInstanceEditVlansMap2k_Type(OctetString):
    """Custom type stpxMSTInstanceEditVlansMap2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMSTInstanceEditVlansMap2k_Type.__name__ = "OctetString"
_StpxMSTInstanceEditVlansMap2k_Object = MibTableColumn
stpxMSTInstanceEditVlansMap2k = _StpxMSTInstanceEditVlansMap2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 9, 1, 3),
    _StpxMSTInstanceEditVlansMap2k_Type()
)
stpxMSTInstanceEditVlansMap2k.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditVlansMap2k.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditVlansMap2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 1024 through 2047. The first octet corresponds to VLANs with VlanIndex values of 1024 through 1031; the second octet to VLANs 1032 through 1039; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. Each VLAN can only be mapped to one unique MST instance in the range from 1 to stpxMSTMaxInstanceNumber. If the bit corresponding to a VLAN is changed from '1' to '0', then that VLAN will be automatically mapped to MST instance 0 by the device. This object is deprecated and replaced by stpxSMSTInstanceEditVlansMap1k2k.")


class _StpxMSTInstanceEditVlansMap3k_Type(OctetString):
    """Custom type stpxMSTInstanceEditVlansMap3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMSTInstanceEditVlansMap3k_Type.__name__ = "OctetString"
_StpxMSTInstanceEditVlansMap3k_Object = MibTableColumn
stpxMSTInstanceEditVlansMap3k = _StpxMSTInstanceEditVlansMap3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 9, 1, 4),
    _StpxMSTInstanceEditVlansMap3k_Type()
)
stpxMSTInstanceEditVlansMap3k.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditVlansMap3k.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditVlansMap3k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 3071. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. Each VLAN can only be mapped to one unique MST instance in the range from 1 to stpxMSTMaxInstanceNumber. If the bit corresponding to a VLAN is changed from '1' to '0', then that VLAN will be automatically mapped to MST instance 0 by the device. This object is deprecated and replaced by stpxSMSTInstanceEditVlansMap3k4k.")


class _StpxMSTInstanceEditVlansMap4k_Type(OctetString):
    """Custom type stpxMSTInstanceEditVlansMap4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_StpxMSTInstanceEditVlansMap4k_Type.__name__ = "OctetString"
_StpxMSTInstanceEditVlansMap4k_Object = MibTableColumn
stpxMSTInstanceEditVlansMap4k = _StpxMSTInstanceEditVlansMap4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 9, 1, 5),
    _StpxMSTInstanceEditVlansMap4k_Type()
)
stpxMSTInstanceEditVlansMap4k.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditVlansMap4k.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTInstanceEditVlansMap4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 3072 through 4095. The first octet corresponds to VLANs with VlanIndex values of 3072 through 3079; the second octet to VLANs 3080 through 3087; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. Each VLAN can only be mapped to one unique MST instance in the range from 1 to stpxMSTMaxInstanceNumber. If the bit corresponding to a VLAN is changed from '1' to '0', then that VLAN will be automatically mapped to MST instance 0 by the device. This object is deprecated and replaced by stpxSMSTInstanceEditVlansMap3k4k.")
_StpxPreferredMSTInstancesTable_Object = MibTable
stpxPreferredMSTInstancesTable = _StpxPreferredMSTInstancesTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 10)
)
if mibBuilder.loadTexts:
    stpxPreferredMSTInstancesTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxPreferredMSTInstancesTable.setDescription("The table containing indications of which MST instances are preferred on which trunk ports. The preferred MST instances on a trunk port have a lower Path Cost value compared with the MST instances on the trunk not in the preferred list.")
_StpxPreferredMSTInstancesEntry_Object = MibTableRow
stpxPreferredMSTInstancesEntry = _StpxPreferredMSTInstancesEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 10, 1)
)
if mibBuilder.loadTexts:
    stpxPreferredMSTInstancesEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxPreferredMSTInstancesEntry.setDescription("An entry indicating which MST instances are preferred on a specific trunk port.")


class _StpxPreferredMSTInstancesMap_Type(OctetString):
    """Custom type stpxPreferredMSTInstancesMap based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_StpxPreferredMSTInstancesMap_Type.__name__ = "OctetString"
_StpxPreferredMSTInstancesMap_Object = MibTableColumn
stpxPreferredMSTInstancesMap = _StpxPreferredMSTInstancesMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 10, 1, 1),
    _StpxPreferredMSTInstancesMap_Type()
)
stpxPreferredMSTInstancesMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxPreferredMSTInstancesMap.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxPreferredMSTInstancesMap.setDescription("A string of octets containing one bit per MST instances on this trunk port. The first octet corresponds to MST instances of 0 through 7; the second octet to MST instances 8 through 15; etc. The most significant bit of each octet corresponds to the lowest MST instance value in that octet. The number of bits for this mib object will be determined by the value of stpxMSTMaxInstanceNumber. For each instance, if it is preferred on this trunk port, then the bit corresponding to that instance is set to '1'.")
_StpxMSTPortTable_Object = MibTable
stpxMSTPortTable = _StpxMSTPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 11)
)
if mibBuilder.loadTexts:
    stpxMSTPortTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortTable.setDescription("A table containing port information for the MST Protocol on all the bridge ports existing on the system.")
_StpxMSTPortEntry_Object = MibTableRow
stpxMSTPortEntry = _StpxMSTPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 11, 1)
)
stpxMSTPortEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxMSTPortIndex"),
)
if mibBuilder.loadTexts:
    stpxMSTPortEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortEntry.setDescription("An entry with port information for the MST Protocol on a bridge port.")


class _StpxMSTPortIndex_Type(Integer32):
    """Custom type stpxMSTPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxMSTPortIndex_Type.__name__ = "Integer32"
_StpxMSTPortIndex_Object = MibTableColumn
stpxMSTPortIndex = _StpxMSTPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 11, 1, 1),
    _StpxMSTPortIndex_Type()
)
stpxMSTPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxMSTPortIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxMSTPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxMSTPortAdminLinkType_Type(Integer32):
    """Custom type stpxMSTPortAdminLinkType based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("pointToPoint", 1),
          ("shared", 2),
          ("auto", 3))
    )


_StpxMSTPortAdminLinkType_Type.__name__ = "Integer32"
_StpxMSTPortAdminLinkType_Object = MibTableColumn
stpxMSTPortAdminLinkType = _StpxMSTPortAdminLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 11, 1, 2),
    _StpxMSTPortAdminLinkType_Type()
)
stpxMSTPortAdminLinkType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTPortAdminLinkType.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortAdminLinkType.setDescription("Indicates the administrative link type configuration of a bridge port for the MST protocol. pointToPoint -- the port is administratively configured to be connected to a point-to-point link. shared -- the port is administratively configured to be connected to a shared medium. auto -- the administrative configuration of the port's link type depends on link duplex of the port. If the port link is full-duplex, the administrative link type configuration on this port will be taken as pointTopoint(1). If the port link is half-duplex, the administrative link type configuration on this port will be taken as shared(2). This configuration of this object only takes effect when the stpxSpanningTreeType is mst(4) or rapidPvstPlus(5). stpxMSTPortAdminLinkType is deprecated and replaced with stpxRSTPPortAdminLinkType.")


class _StpxMSTPortOperLinkType_Type(Integer32):
    """Custom type stpxMSTPortOperLinkType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("pointToPoint", 1),
          ("shared", 2),
          ("other", 3))
    )


_StpxMSTPortOperLinkType_Type.__name__ = "Integer32"
_StpxMSTPortOperLinkType_Object = MibTableColumn
stpxMSTPortOperLinkType = _StpxMSTPortOperLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 11, 1, 3),
    _StpxMSTPortOperLinkType_Type()
)
stpxMSTPortOperLinkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTPortOperLinkType.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortOperLinkType.setDescription("Indicates the operational link type of a bridge port for the MST protocol. pointToPoint -- the port is operationally connected to a point-to-point link. shared -- the port is operationally connected to a shared medium. other -- none of the above. This object is only instantiated when the object value of stpxSpanningTreeType is mst(4). stpxMSTPortOperLinkType is deprecated and replaced with stpxRSTPPortOperLinkType.")
_StpxMSTPortProtocolMigration_Type = TruthValue
_StpxMSTPortProtocolMigration_Object = MibTableColumn
stpxMSTPortProtocolMigration = _StpxMSTPortProtocolMigration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 11, 1, 4),
    _StpxMSTPortProtocolMigration_Type()
)
stpxMSTPortProtocolMigration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTPortProtocolMigration.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortProtocolMigration.setReference("IEEE 802.1w clause 14.8.2.4, 17.26.")
if mibBuilder.loadTexts:
    stpxMSTPortProtocolMigration.setDescription("The protocol migration control on this port. When the object value of stpxSpanningTreeType is mst(4) or rapidPvstPlus(5), setting true(1) to this object forces the device to try using version 2 BPDUs on this port. When the object value of stpxSpanningTreeType is neither mst(4) nor rapidPvstPlus(5), setting true(1) to this object has no effect. Setting false(2) to this object has no effect. This object always returns false(2) when read. stpxMSTPortProtocolMigration is deprecated and replaced with stpxRSTPPortProtocolMigration.")


class _StpxMSTPortStatus_Type(Bits):
    """Custom type stpxMSTPortStatus based on Bits"""
    namedValues = NamedValues(
        *(("edge", 0),
          ("boundary", 1),
          ("pvst", 2),
          ("stp", 3))
    )

_StpxMSTPortStatus_Type.__name__ = "Bits"
_StpxMSTPortStatus_Object = MibTableColumn
stpxMSTPortStatus = _StpxMSTPortStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 11, 1, 5),
    _StpxMSTPortStatus_Type()
)
stpxMSTPortStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTPortStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortStatus.setDescription("Indicates the operational status of the port for the MST protocol. edge -- this port is an edge port for the MST region. boundary -- this port is a boundary port for the MST region. pvst -- this port is connected to a PVST/PVST+ bridge. stp -- this port is connected to a Single Spanning Tree bridge. This object is only instantiated when the object value of stpxSpanningTreeType is mst(4). This object is deprecated and replaced by stpxSMSTPortStatus.")
_StpxMSTPortRoleTable_Object = MibTable
stpxMSTPortRoleTable = _StpxMSTPortRoleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 12)
)
if mibBuilder.loadTexts:
    stpxMSTPortRoleTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortRoleTable.setDescription("A table containing a list of the bridge ports for a particular MST instance. This table is only instantiated when the stpxSpanningTreeType is mst(4). This table is deprecated and replaced with stpxRSTPPortRoleTable.")
_StpxMSTPortRoleEntry_Object = MibTableRow
stpxMSTPortRoleEntry = _StpxMSTPortRoleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 12, 1)
)
stpxMSTPortRoleEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxMSTPortRoleInstanceIndex"),
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxMSTPortRolePortIndex"),
)
if mibBuilder.loadTexts:
    stpxMSTPortRoleEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortRoleEntry.setDescription("An entry containing the port role information for the MST protocol on a port for a particular MST instance existing on the system.")


class _StpxMSTPortRoleInstanceIndex_Type(Integer32):
    """Custom type stpxMSTPortRoleInstanceIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_StpxMSTPortRoleInstanceIndex_Type.__name__ = "Integer32"
_StpxMSTPortRoleInstanceIndex_Object = MibTableColumn
stpxMSTPortRoleInstanceIndex = _StpxMSTPortRoleInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 12, 1, 1),
    _StpxMSTPortRoleInstanceIndex_Type()
)
stpxMSTPortRoleInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxMSTPortRoleInstanceIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortRoleInstanceIndex.setDescription("The MST instance id within the range of 0 to stpxMSTMaxInstanceNumber.")


class _StpxMSTPortRolePortIndex_Type(Integer32):
    """Custom type stpxMSTPortRolePortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxMSTPortRolePortIndex_Type.__name__ = "Integer32"
_StpxMSTPortRolePortIndex_Object = MibTableColumn
stpxMSTPortRolePortIndex = _StpxMSTPortRolePortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 12, 1, 2),
    _StpxMSTPortRolePortIndex_Type()
)
stpxMSTPortRolePortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxMSTPortRolePortIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortRolePortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxMSTPortRolePortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxMSTPortRoleValue_Type(Integer32):
    """Custom type stpxMSTPortRoleValue based on Integer32"""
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
        *(("disabled", 1),
          ("root", 2),
          ("designated", 3),
          ("alternate", 4),
          ("backUp", 5),
          ("boundary", 6),
          ("master", 7))
    )


_StpxMSTPortRoleValue_Type.__name__ = "Integer32"
_StpxMSTPortRoleValue_Object = MibTableColumn
stpxMSTPortRoleValue = _StpxMSTPortRoleValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 12, 1, 3),
    _StpxMSTPortRoleValue_Type()
)
stpxMSTPortRoleValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxMSTPortRoleValue.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTPortRoleValue.setDescription("Indicates the port role on a particular MST instance for the MST protocol. disabled -- this port has no role on this MST instance. root -- this port has the role of root port on this MST instance. designated -- this port has the role of designated port on this MST instance. alternate -- this port has the role of alternate port on this MST instance. backUp -- this port has the role of backup port on this MST instance. boundary -- this port has the role of boundary port on this MST instance. master -- this port has the role of master port on this MST instance.")


class _StpxMSTMaxHopCount_Type(Integer32):
    """Custom type stpxMSTMaxHopCount based on Integer32"""
    defaultValue = 20

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 40),
    )


_StpxMSTMaxHopCount_Type.__name__ = "Integer32"
_StpxMSTMaxHopCount_Object = MibScalar
stpxMSTMaxHopCount = _StpxMSTMaxHopCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 11, 13),
    _StpxMSTMaxHopCount_Type()
)
stpxMSTMaxHopCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxMSTMaxHopCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTMaxHopCount.setDescription("The maximum number of hops for the MST region. This object will take on value of 40 if the object value of stpxSMSTMaxHopCount is greater than 40. This object is deprecated and replaced by stpxSMSTMaxHopCount.")
_StpxRSTPObjects_ObjectIdentity = ObjectIdentity
stpxRSTPObjects = _StpxRSTPObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12)
)
_StpxRSTPPortTable_Object = MibTable
stpxRSTPPortTable = _StpxRSTPPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 1)
)
if mibBuilder.loadTexts:
    stpxRSTPPortTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortTable.setDescription("A table containing port information for the RSTP Protocol on all the bridge ports existing in the system.")
_StpxRSTPPortEntry_Object = MibTableRow
stpxRSTPPortEntry = _StpxRSTPPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 1, 1)
)
stpxRSTPPortEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxRSTPPortIndex"),
)
if mibBuilder.loadTexts:
    stpxRSTPPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortEntry.setDescription("An entry with port information for the RSTP Protocol on a bridge port.")


class _StpxRSTPPortIndex_Type(Integer32):
    """Custom type stpxRSTPPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxRSTPPortIndex_Type.__name__ = "Integer32"
_StpxRSTPPortIndex_Object = MibTableColumn
stpxRSTPPortIndex = _StpxRSTPPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 1, 1, 1),
    _StpxRSTPPortIndex_Type()
)
stpxRSTPPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxRSTPPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxRSTPPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxRSTPPortAdminLinkType_Type(Integer32):
    """Custom type stpxRSTPPortAdminLinkType based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("pointToPoint", 1),
          ("shared", 2),
          ("auto", 3))
    )


_StpxRSTPPortAdminLinkType_Type.__name__ = "Integer32"
_StpxRSTPPortAdminLinkType_Object = MibTableColumn
stpxRSTPPortAdminLinkType = _StpxRSTPPortAdminLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 1, 1, 2),
    _StpxRSTPPortAdminLinkType_Type()
)
stpxRSTPPortAdminLinkType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxRSTPPortAdminLinkType.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortAdminLinkType.setDescription("Indicates the administrative link type configuration of a bridge port for the RSTP protocol. pointToPoint -- the port is administratively configured to be connected to a point-to-point link. shared -- the port is administratively configured to be connected to a shared medium. auto -- the administrative configuration of the port's link type depends on link duplex of the port. If the port link is full-duplex, the administrative link type configuration on this port will be taken as pointTopoint(1). If the port link is half-duplex, the administrative link type configuration on this port will be taken as shared(2). This configuration of this object only takes effect when the stpxSpanningTreeType is mst(4) or rapidPvstPlus(5).")


class _StpxRSTPPortOperLinkType_Type(Integer32):
    """Custom type stpxRSTPPortOperLinkType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("pointToPoint", 1),
          ("shared", 2),
          ("other", 3))
    )


_StpxRSTPPortOperLinkType_Type.__name__ = "Integer32"
_StpxRSTPPortOperLinkType_Object = MibTableColumn
stpxRSTPPortOperLinkType = _StpxRSTPPortOperLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 1, 1, 3),
    _StpxRSTPPortOperLinkType_Type()
)
stpxRSTPPortOperLinkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxRSTPPortOperLinkType.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortOperLinkType.setDescription("Indicates the operational link type of a bridge port for the RSTP protocol. pointToPoint -- the port is operationally connected to a point-to-point link. shared -- the port is operationally connected to a shared medium. other -- none of the above. This object is only instantiated when the object value of stpxSpanningTreeType is mst(4) or rapidPvstPlus(5).")
_StpxRSTPPortProtocolMigration_Type = TruthValue
_StpxRSTPPortProtocolMigration_Object = MibTableColumn
stpxRSTPPortProtocolMigration = _StpxRSTPPortProtocolMigration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 1, 1, 4),
    _StpxRSTPPortProtocolMigration_Type()
)
stpxRSTPPortProtocolMigration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxRSTPPortProtocolMigration.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortProtocolMigration.setReference("IEEE 802.1w clause 14.8.2.4, 17.26.")
if mibBuilder.loadTexts:
    stpxRSTPPortProtocolMigration.setDescription("The protocol migration control on this port. When the object value of stpxSpanningTreeType is mst(4) or rapidPvstPlus(5), setting true(1) to this object forces the device to try using version 2 BPDUs on this port. When the object value of stpxSpanningTreeType is neither mst(4) nor rapidPvstPlus(5), setting true(1) to this object has no effect. Setting false(2) to this object has no effect. This object always returns false(2) when read.")
_StpxRSTPPortRoleTable_Object = MibTable
stpxRSTPPortRoleTable = _StpxRSTPPortRoleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 2)
)
if mibBuilder.loadTexts:
    stpxRSTPPortRoleTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortRoleTable.setDescription("A table containing a list of the bridge ports for a particular Spanning Tree instance. This table is only instantiated when the stpxSpanningTreeType is mst(4) or rapidPvstPlus(5).")
_StpxRSTPPortRoleEntry_Object = MibTableRow
stpxRSTPPortRoleEntry = _StpxRSTPPortRoleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 2, 1)
)
stpxRSTPPortRoleEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxRSTPPortRoleInstanceIndex"),
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxRSTPPortRolePortIndex"),
)
if mibBuilder.loadTexts:
    stpxRSTPPortRoleEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortRoleEntry.setDescription("An entry containing the port role information for the RSTP protocol on a port for a particular Spanning Tree instance.")


class _StpxRSTPPortRoleInstanceIndex_Type(Integer32):
    """Custom type stpxRSTPPortRoleInstanceIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_StpxRSTPPortRoleInstanceIndex_Type.__name__ = "Integer32"
_StpxRSTPPortRoleInstanceIndex_Object = MibTableColumn
stpxRSTPPortRoleInstanceIndex = _StpxRSTPPortRoleInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 2, 1, 1),
    _StpxRSTPPortRoleInstanceIndex_Type()
)
stpxRSTPPortRoleInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxRSTPPortRoleInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortRoleInstanceIndex.setDescription("The Spanning Tree instance id, it can either be a VLAN number if the stpxSpanningTreeType is rapidPvstPlus(5) or an MST instance id if the stpxSpanningTreeType is mst(4).")


class _StpxRSTPPortRolePortIndex_Type(Integer32):
    """Custom type stpxRSTPPortRolePortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxRSTPPortRolePortIndex_Type.__name__ = "Integer32"
_StpxRSTPPortRolePortIndex_Object = MibTableColumn
stpxRSTPPortRolePortIndex = _StpxRSTPPortRolePortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 2, 1, 2),
    _StpxRSTPPortRolePortIndex_Type()
)
stpxRSTPPortRolePortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxRSTPPortRolePortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortRolePortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxRSTPPortRolePortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxRSTPPortRoleValue_Type(Integer32):
    """Custom type stpxRSTPPortRoleValue based on Integer32"""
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
        *(("disabled", 1),
          ("root", 2),
          ("designated", 3),
          ("alternate", 4),
          ("backUp", 5),
          ("boundary", 6),
          ("master", 7))
    )


_StpxRSTPPortRoleValue_Type.__name__ = "Integer32"
_StpxRSTPPortRoleValue_Object = MibTableColumn
stpxRSTPPortRoleValue = _StpxRSTPPortRoleValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 2, 1, 3),
    _StpxRSTPPortRoleValue_Type()
)
stpxRSTPPortRoleValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxRSTPPortRoleValue.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPPortRoleValue.setDescription("Indicates the port role on a particular Spanning Tree instance for the RSTP protocol. disabled -- this port has no role in this Spanning Tree instance. root -- this port has the role of root port in this Spanning Tree instance. designated -- this port has the role of designated port in this Spanning Tree instance. alternate -- this port has the role of alternate port in this Spanning Tree instance. backUp -- this port has the role of backup port in this Spanning Tree instance. boundary -- this port has the role of boundary port in this Spanning Tree instance. master -- this port has the role of master port in this Spanning Tree instance. This object could have a value of 'boundary' or 'master' only when the object value of stpxSpanningTreeType is mst(4).")
_StpxRSTPTransmitHoldCount_Type = Unsigned32
_StpxRSTPTransmitHoldCount_Object = MibScalar
stpxRSTPTransmitHoldCount = _StpxRSTPTransmitHoldCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 12, 3),
    _StpxRSTPTransmitHoldCount_Type()
)
stpxRSTPTransmitHoldCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxRSTPTransmitHoldCount.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPTransmitHoldCount.setDescription("The Transmit Hold Count.")
_StpxRPVSTObjects_ObjectIdentity = ObjectIdentity
stpxRPVSTObjects = _StpxRPVSTObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 13)
)
_StpxRPVSTPortTable_Object = MibTable
stpxRPVSTPortTable = _StpxRPVSTPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 13, 1)
)
if mibBuilder.loadTexts:
    stpxRPVSTPortTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxRPVSTPortTable.setDescription("A table containing a list of the bridge ports for a particular Spanning Tree Instance. This table is only instantiated when the object value of stpxSpanningTreeType is rapidPvstPlus(5).")
_StpxRPVSTPortEntry_Object = MibTableRow
stpxRPVSTPortEntry = _StpxRPVSTPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 13, 1, 1)
)
stpxRPVSTPortEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTPortVlanIndex"),
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTPortIndex"),
)
if mibBuilder.loadTexts:
    stpxRPVSTPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxRPVSTPortEntry.setDescription("An entry with port status information on a bridge port for a particular Spanning Tree Instance.")
_StpxRPVSTPortVlanIndex_Type = VlanIndex
_StpxRPVSTPortVlanIndex_Object = MibTableColumn
stpxRPVSTPortVlanIndex = _StpxRPVSTPortVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 13, 1, 1, 1),
    _StpxRPVSTPortVlanIndex_Type()
)
stpxRPVSTPortVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxRPVSTPortVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxRPVSTPortVlanIndex.setDescription("The VLAN id of the VLAN.")


class _StpxRPVSTPortIndex_Type(Integer32):
    """Custom type stpxRPVSTPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxRPVSTPortIndex_Type.__name__ = "Integer32"
_StpxRPVSTPortIndex_Object = MibTableColumn
stpxRPVSTPortIndex = _StpxRPVSTPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 13, 1, 1, 2),
    _StpxRPVSTPortIndex_Type()
)
stpxRPVSTPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxRPVSTPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxRPVSTPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxRPVSTPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxRPVSTPortStatus_Type(Bits):
    """Custom type stpxRPVSTPortStatus based on Bits"""
    namedValues = NamedValues(
        *(("edge", 0),
          ("unused1", 1),
          ("unused2", 2),
          ("stp", 3),
          ("dispute", 4))
    )

_StpxRPVSTPortStatus_Type.__name__ = "Bits"
_StpxRPVSTPortStatus_Object = MibTableColumn
stpxRPVSTPortStatus = _StpxRPVSTPortStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 13, 1, 1, 3),
    _StpxRPVSTPortStatus_Type()
)
stpxRPVSTPortStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxRPVSTPortStatus.setStatus("current")
if mibBuilder.loadTexts:
    stpxRPVSTPortStatus.setDescription("Indicates the operational status of the port for the Rapid PVST+ protocol. edge -- this port is an edge port for the RST region. unused1 -- unused bit 1. unused2 -- unused bit 2. stp -- this port is connected to a Single Spanning Tree/PVST+ bridge. dispute -- this port, as a designated port, received an inferior BPDU with a designated role and the learning bit being set.")
_StpxSMSTObjects_ObjectIdentity = ObjectIdentity
stpxSMSTObjects = _StpxSMSTObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14)
)
_StpxSMSTMaxInstances_Type = Unsigned32
_StpxSMSTMaxInstances_Object = MibScalar
stpxSMSTMaxInstances = _StpxSMSTMaxInstances_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 1),
    _StpxSMSTMaxInstances_Type()
)
stpxSMSTMaxInstances.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTMaxInstances.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTMaxInstances.setDescription("The maximum number of MST instances that can be supported by the device for IEEE MST.")
_StpxSMSTMaxInstanceID_Type = Unsigned32
_StpxSMSTMaxInstanceID_Object = MibScalar
stpxSMSTMaxInstanceID = _StpxSMSTMaxInstanceID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 2),
    _StpxSMSTMaxInstanceID_Type()
)
stpxSMSTMaxInstanceID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTMaxInstanceID.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTMaxInstanceID.setDescription("The maximum MST instance ID that can be supported by the device for IEEE MST.")
_StpxSMSTRegionRevision_Type = Unsigned32
_StpxSMSTRegionRevision_Object = MibScalar
stpxSMSTRegionRevision = _StpxSMSTRegionRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 3),
    _StpxSMSTRegionRevision_Type()
)
stpxSMSTRegionRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTRegionRevision.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTRegionRevision.setDescription("The operational region version for IEEE MST.")
_StpxSMSTRegionEditRevision_Type = Unsigned32
_StpxSMSTRegionEditRevision_Object = MibScalar
stpxSMSTRegionEditRevision = _StpxSMSTRegionEditRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 4),
    _StpxSMSTRegionEditRevision_Type()
)
stpxSMSTRegionEditRevision.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxSMSTRegionEditRevision.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTRegionEditRevision.setDescription("The MST region version in the Edit Buffer for IEEE MST. This object is only instantiated when the stpxMSTRegionEditBufferStatus has the value of acquiredBySnmp(2).")
_StpxSMSTInstanceTable_Object = MibTable
stpxSMSTInstanceTable = _StpxSMSTInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 5)
)
if mibBuilder.loadTexts:
    stpxSMSTInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceTable.setDescription("This table contains MST instance information for IEEE MST.")
_StpxSMSTInstanceEntry_Object = MibTableRow
stpxSMSTInstanceEntry = _StpxSMSTInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 5, 1)
)
stpxSMSTInstanceEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceIndex"),
)
if mibBuilder.loadTexts:
    stpxSMSTInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEntry.setDescription("A conceptual row containing the MST instance information for IEEE MST.")
_StpxSMSTInstanceIndex_Type = Unsigned32
_StpxSMSTInstanceIndex_Object = MibTableColumn
stpxSMSTInstanceIndex = _StpxSMSTInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 5, 1, 1),
    _StpxSMSTInstanceIndex_Type()
)
stpxSMSTInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxSMSTInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceIndex.setDescription("The MST instance ID, the value of which is in the range from 0 to stpxSMSTMaxInstanceID.")


class _StpxSMSTInstanceVlansMapped1k2k_Type(OctetString):
    """Custom type stpxSMSTInstanceVlansMapped1k2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_StpxSMSTInstanceVlansMapped1k2k_Type.__name__ = "OctetString"
_StpxSMSTInstanceVlansMapped1k2k_Object = MibTableColumn
stpxSMSTInstanceVlansMapped1k2k = _StpxSMSTInstanceVlansMapped1k2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 5, 1, 2),
    _StpxSMSTInstanceVlansMapped1k2k_Type()
)
stpxSMSTInstanceVlansMapped1k2k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTInstanceVlansMapped1k2k.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceVlansMapped1k2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 0 through 2047. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. If the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value of zero.")


class _StpxSMSTInstanceVlansMapped3k4k_Type(OctetString):
    """Custom type stpxSMSTInstanceVlansMapped3k4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_StpxSMSTInstanceVlansMapped3k4k_Type.__name__ = "OctetString"
_StpxSMSTInstanceVlansMapped3k4k_Object = MibTableColumn
stpxSMSTInstanceVlansMapped3k4k = _StpxSMSTInstanceVlansMapped3k4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 5, 1, 3),
    _StpxSMSTInstanceVlansMapped3k4k_Type()
)
stpxSMSTInstanceVlansMapped3k4k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTInstanceVlansMapped3k4k.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceVlansMapped3k4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 4095. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. If the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value of zero.")


class _StpxSMSTInstanceRemainingHopCount_Type(Integer32):
    """Custom type stpxSMSTInstanceRemainingHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_StpxSMSTInstanceRemainingHopCount_Type.__name__ = "Integer32"
_StpxSMSTInstanceRemainingHopCount_Object = MibTableColumn
stpxSMSTInstanceRemainingHopCount = _StpxSMSTInstanceRemainingHopCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 5, 1, 4),
    _StpxSMSTInstanceRemainingHopCount_Type()
)
stpxSMSTInstanceRemainingHopCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTInstanceRemainingHopCount.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceRemainingHopCount.setDescription("The remaining hop count for this MST instance. If this object value is not applicable on an MST instance, then the value retrieved for this object for that MST instance will be -1. This object is only instantiated when the object value of stpxSpanningTreeType is mst(4).")


class _StpxSMSTInstanceCISTRegionalRoot_Type(OctetString):
    """Custom type stpxSMSTInstanceCISTRegionalRoot based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8


_StpxSMSTInstanceCISTRegionalRoot_Type.__name__ = "OctetString"
_StpxSMSTInstanceCISTRegionalRoot_Object = MibTableColumn
stpxSMSTInstanceCISTRegionalRoot = _StpxSMSTInstanceCISTRegionalRoot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 5, 1, 5),
    _StpxSMSTInstanceCISTRegionalRoot_Type()
)
stpxSMSTInstanceCISTRegionalRoot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTInstanceCISTRegionalRoot.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceCISTRegionalRoot.setReference("IEEE 802.1S-2002: Section 13.9.")
if mibBuilder.loadTexts:
    stpxSMSTInstanceCISTRegionalRoot.setDescription("Indicates the Bridge Identifier (refer to BridgeId defined in BRIDGE-MIB) of CIST (Common and Internal Spanning Tree) Regional Root for the MST region. This object is only instantiated when the object value of stpxSpanningTreeType is mst(4) and stpxSMSTInstanceIndex is 0.")
_StpxSMSTInstanceCISTIntRootCost_Type = Unsigned32
_StpxSMSTInstanceCISTIntRootCost_Object = MibTableColumn
stpxSMSTInstanceCISTIntRootCost = _StpxSMSTInstanceCISTIntRootCost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 5, 1, 6),
    _StpxSMSTInstanceCISTIntRootCost_Type()
)
stpxSMSTInstanceCISTIntRootCost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTInstanceCISTIntRootCost.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceCISTIntRootCost.setReference("IEEE 802.1S-2002: Section 13.9.")
if mibBuilder.loadTexts:
    stpxSMSTInstanceCISTIntRootCost.setDescription("Indicates the CIST Internal Root Path Cost, i.e., the path cost to the CIST Regional Root as specified by the corresponding stpxSMSTInstanceCISTRegionalRoot for the MST region. This object is only instantiated when the object value of stpxSpanningTreeType is mst(4) and stpxSMSTInstanceIndex is 0.")
_StpxSMSTInstanceEditTable_Object = MibTable
stpxSMSTInstanceEditTable = _StpxSMSTInstanceEditTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 6)
)
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditTable.setDescription("This table contains MST instance information in the Edit Buffer. This table is only instantiated when the object value of stpxMSTRegionEditBufferStatus has the value of acquiredBySnmp(2).")
_StpxSMSTInstanceEditEntry_Object = MibTableRow
stpxSMSTInstanceEditEntry = _StpxSMSTInstanceEditEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 6, 1)
)
stpxSMSTInstanceEditEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceEditIndex"),
)
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditEntry.setDescription("A conceptual row containing MST instance information in the Edit Buffer. The total number of entries in this table has to be less than or equal to the object value of stpxSMSTMaxInstances.")
_StpxSMSTInstanceEditIndex_Type = Unsigned32
_StpxSMSTInstanceEditIndex_Object = MibTableColumn
stpxSMSTInstanceEditIndex = _StpxSMSTInstanceEditIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 6, 1, 1),
    _StpxSMSTInstanceEditIndex_Type()
)
stpxSMSTInstanceEditIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditIndex.setDescription("The MST instance ID, the value of which is in the range from 0 to stpxSMSTMaxInstanceID. The instances of this table entry with stpxSMSTInstanceEditIndex of zero is automatically created by the device and can not modified.")


class _StpxSMSTInstanceEditVlansMap1k2k_Type(OctetString):
    """Custom type stpxSMSTInstanceEditVlansMap1k2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_StpxSMSTInstanceEditVlansMap1k2k_Type.__name__ = "OctetString"
_StpxSMSTInstanceEditVlansMap1k2k_Object = MibTableColumn
stpxSMSTInstanceEditVlansMap1k2k = _StpxSMSTInstanceEditVlansMap1k2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 6, 1, 2),
    _StpxSMSTInstanceEditVlansMap1k2k_Type()
)
stpxSMSTInstanceEditVlansMap1k2k.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditVlansMap1k2k.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditVlansMap1k2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 0 through 2047. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. Each VLAN can only be mapped to one unique MST instance with the range from 0 to stpxSMSTMaxInstanceNumber. If the bit corresponding to a VLAN is changed from '1' to '0', then that VLAN will be automatically mapped to SMST instance 0 by the device. If the bit corresponding to a VLAN is changed from '0' to '1', then that VLAN will be automatically removed from the MST instance this VLAN was previously mapped to. If the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value of zero.")


class _StpxSMSTInstanceEditVlansMap3k4k_Type(OctetString):
    """Custom type stpxSMSTInstanceEditVlansMap3k4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_StpxSMSTInstanceEditVlansMap3k4k_Type.__name__ = "OctetString"
_StpxSMSTInstanceEditVlansMap3k4k_Object = MibTableColumn
stpxSMSTInstanceEditVlansMap3k4k = _StpxSMSTInstanceEditVlansMap3k4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 6, 1, 3),
    _StpxSMSTInstanceEditVlansMap3k4k_Type()
)
stpxSMSTInstanceEditVlansMap3k4k.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditVlansMap3k4k.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditVlansMap3k4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 4095. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is mapped to this MST instance, then the bit corresponding to that VLAN is set to '1'. Each VLAN can only be mapped to one unique MST instance with the range from 0 to stpxSMSTMaxInstanceNumber. If the bit corresponding to a VLAN is changed from '1' to '0', then that VLAN will be automatically mapped to SMST instance 0 by the device. If the bit corresponding to a VLAN is changed from '0' to '1', then that VLAN will be automatically removed from the MST instance this VLAN was previously mapped to. If the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value of zero.")
_StpxSMSTInstanceEditRowStatus_Type = RowStatus
_StpxSMSTInstanceEditRowStatus_Object = MibTableColumn
stpxSMSTInstanceEditRowStatus = _StpxSMSTInstanceEditRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 6, 1, 4),
    _StpxSMSTInstanceEditRowStatus_Type()
)
stpxSMSTInstanceEditRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditRowStatus.setDescription("This object controls the creation and deletion of a row in stpxSMSTInstanceEditTable. When creating an entry in this table, 'createAndGo' method is used and the value of this object is set to 'active'. Deactivation of an 'active' entry is not allowed. When deleting an entry in this table, 'destroy' method is used. Once a row becomes active, value in any other column within such a row may be modified. When a row is active, setting the instance of stpxSMSTInstanceEditVlansMap1k2k stpxSMSTInstanceEditVlansMap3k4k for the same MST instance both to the value of zero length can not be allowed.")
_StpxSMSTPortTable_Object = MibTable
stpxSMSTPortTable = _StpxSMSTPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 7)
)
if mibBuilder.loadTexts:
    stpxSMSTPortTable.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortTable.setDescription("A table containing port information for the MST Protocol on all the bridge ports existing on the system. This table is only instantiated when the object value of stpxSpanningTreeType is mst(4)")
_StpxSMSTPortEntry_Object = MibTableRow
stpxSMSTPortEntry = _StpxSMSTPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 7, 1)
)
stpxSMSTPortEntry.setIndexNames(
    (0, "CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortIndex"),
)
if mibBuilder.loadTexts:
    stpxSMSTPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortEntry.setDescription("An entry with port information for the MST protocol on a bridge port.")


class _StpxSMSTPortIndex_Type(Integer32):
    """Custom type stpxSMSTPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_StpxSMSTPortIndex_Type.__name__ = "Integer32"
_StpxSMSTPortIndex_Object = MibTableColumn
stpxSMSTPortIndex = _StpxSMSTPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 7, 1, 1),
    _StpxSMSTPortIndex_Type()
)
stpxSMSTPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stpxSMSTPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortIndex.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    stpxSMSTPortIndex.setDescription("The value of dot1dBasePort (i.e. dot1dBridge.1.4) for the bridge port.")


class _StpxSMSTPortStatus_Type(Bits):
    """Custom type stpxSMSTPortStatus based on Bits"""
    namedValues = NamedValues(
        *(("edge", 0),
          ("boundary", 1),
          ("pvst", 2),
          ("stp", 3),
          ("dispute", 4),
          ("rstp", 5))
    )

_StpxSMSTPortStatus_Type.__name__ = "Bits"
_StpxSMSTPortStatus_Object = MibTableColumn
stpxSMSTPortStatus = _StpxSMSTPortStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 7, 1, 2),
    _StpxSMSTPortStatus_Type()
)
stpxSMSTPortStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTPortStatus.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortStatus.setDescription("Indicates the operational status of the port for the MST protocol. edge -- this port is an edge port for the MST region. boundary -- this port is a boundary port for the MST region. pvst -- this port is connected to a PVST/PVST+ bridge. stp -- this port is connected to a Single Spanning Tree bridge. dispute -- this port, as a designated port, received an inferior BPDU with a designated role and the learning bit being set. rstp -- this port is connected to a RSTP bridge or an MST bridge in a different MST region.")
_StpxSMSTPortAdminHelloTime_Type = Unsigned32
_StpxSMSTPortAdminHelloTime_Object = MibTableColumn
stpxSMSTPortAdminHelloTime = _StpxSMSTPortAdminHelloTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 7, 1, 3),
    _StpxSMSTPortAdminHelloTime_Type()
)
stpxSMSTPortAdminHelloTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxSMSTPortAdminHelloTime.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortAdminHelloTime.setUnits("hundredth of seconds")
if mibBuilder.loadTexts:
    stpxSMSTPortAdminHelloTime.setDescription("The adminitratively configured hello time in hundredth of seconds on a port for IEEE MST. The granularity of this timer is 1 second. An agent may return a badValue error if a set is attempted to a value which is not a whole number of seconds. This object value of zero means the hello time is not specifically configured on this port and object value of stpxSMSTPortConfigedHelloTime retrieved for this port will take on the value of dot1dStpBridgeHelloTime defined in BRIDGE-MIB.")
_StpxSMSTPortConfigedHelloTime_Type = Unsigned32
_StpxSMSTPortConfigedHelloTime_Object = MibTableColumn
stpxSMSTPortConfigedHelloTime = _StpxSMSTPortConfigedHelloTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 7, 1, 4),
    _StpxSMSTPortConfigedHelloTime_Type()
)
stpxSMSTPortConfigedHelloTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTPortConfigedHelloTime.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortConfigedHelloTime.setUnits("hundredth of seconds")
if mibBuilder.loadTexts:
    stpxSMSTPortConfigedHelloTime.setDescription("Indicates the effective configuration of the hello time on a port.")


class _StpxSMSTPortOperHelloTime_Type(Integer32):
    """Custom type stpxSMSTPortOperHelloTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_StpxSMSTPortOperHelloTime_Type.__name__ = "Integer32"
_StpxSMSTPortOperHelloTime_Object = MibTableColumn
stpxSMSTPortOperHelloTime = _StpxSMSTPortOperHelloTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 7, 1, 5),
    _StpxSMSTPortOperHelloTime_Type()
)
stpxSMSTPortOperHelloTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTPortOperHelloTime.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortOperHelloTime.setUnits("hundredth of seconds")
if mibBuilder.loadTexts:
    stpxSMSTPortOperHelloTime.setDescription("The operational hello time in hundredth of seconds on a port for IEEE MST. If this object value is not applicable on a port, then the value retrieved on that port will be -1.")


class _StpxSMSTPortAdminMSTMode_Type(Integer32):
    """Custom type stpxSMSTPortAdminMSTMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("preStandard", 1),
          ("auto", 2))
    )


_StpxSMSTPortAdminMSTMode_Type.__name__ = "Integer32"
_StpxSMSTPortAdminMSTMode_Object = MibTableColumn
stpxSMSTPortAdminMSTMode = _StpxSMSTPortAdminMSTMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 7, 1, 6),
    _StpxSMSTPortAdminMSTMode_Type()
)
stpxSMSTPortAdminMSTMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxSMSTPortAdminMSTMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortAdminMSTMode.setDescription("The desired MST mode of this port. preStandard -- this port is administratively configured to transmit pre-standard, i.e. pre IEEE MST, BPDUs. auto -- the BPDU transmission mode of this port is based on automatic detection of neighbor ports.")


class _StpxSMSTPortOperMSTMode_Type(Integer32):
    """Custom type stpxSMSTPortOperMSTMode based on Integer32"""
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
          ("preStandard", 2),
          ("standard", 3))
    )


_StpxSMSTPortOperMSTMode_Type.__name__ = "Integer32"
_StpxSMSTPortOperMSTMode_Object = MibTableColumn
stpxSMSTPortOperMSTMode = _StpxSMSTPortOperMSTMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 7, 1, 7),
    _StpxSMSTPortOperMSTMode_Type()
)
stpxSMSTPortOperMSTMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTPortOperMSTMode.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortOperMSTMode.setDescription("Indicates the current operational MST mode of this port. unknown -- the operational mode is currently unknown. preStandard -- this port is currently operating in pre-standard MSTP BPDU transmission mode. standard -- this port is currently operating in IEEE MST BPDU transmission mode.")
_StpxSMSTMaxHopCount_Type = Unsigned32
_StpxSMSTMaxHopCount_Object = MibScalar
stpxSMSTMaxHopCount = _StpxSMSTMaxHopCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 8),
    _StpxSMSTMaxHopCount_Type()
)
stpxSMSTMaxHopCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxSMSTMaxHopCount.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTMaxHopCount.setDescription("The maximum number of hops for the IEEE MST region.")
_StpxSMSTConfigDigest_Type = StpxMSTConfigurationDigest
_StpxSMSTConfigDigest_Object = MibScalar
stpxSMSTConfigDigest = _StpxSMSTConfigDigest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 9),
    _StpxSMSTConfigDigest_Type()
)
stpxSMSTConfigDigest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTConfigDigest.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTConfigDigest.setReference("IEEE 802.1Q-2003 Section 13.7.")
if mibBuilder.loadTexts:
    stpxSMSTConfigDigest.setDescription("The IEEE MST region configuration digest.")
_StpxSMSTConfigPreStandardDigest_Type = StpxMSTConfigurationDigest
_StpxSMSTConfigPreStandardDigest_Object = MibScalar
stpxSMSTConfigPreStandardDigest = _StpxSMSTConfigPreStandardDigest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 14, 10),
    _StpxSMSTConfigPreStandardDigest_Type()
)
stpxSMSTConfigPreStandardDigest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stpxSMSTConfigPreStandardDigest.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTConfigPreStandardDigest.setDescription("The pre-standard MST region configuration digest.")
_StpxL2GatewayObjects_ObjectIdentity = ObjectIdentity
stpxL2GatewayObjects = _StpxL2GatewayObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 16)
)
_StpxL2GatewayDomainId_Type = Unsigned32
_StpxL2GatewayDomainId_Object = MibScalar
stpxL2GatewayDomainId = _StpxL2GatewayDomainId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 1, 16, 1),
    _StpxL2GatewayDomainId_Type()
)
stpxL2GatewayDomainId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    stpxL2GatewayDomainId.setStatus("current")
if mibBuilder.loadTexts:
    stpxL2GatewayDomainId.setDescription("This object specifies layer2 gateway spanning tree domain identifier.")
_StpxNotifications_ObjectIdentity = ObjectIdentity
stpxNotifications = _StpxNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 2)
)
_StpxNotificationsPrefix_ObjectIdentity = ObjectIdentity
stpxNotificationsPrefix = _StpxNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 2, 0)
)
_StpxMIBConformance_ObjectIdentity = ObjectIdentity
stpxMIBConformance = _StpxMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3)
)
_StpxMIBCompliances_ObjectIdentity = ObjectIdentity
stpxMIBCompliances = _StpxMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1)
)
_StpxMIBGroups_ObjectIdentity = ObjectIdentity
stpxMIBGroups = _StpxMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2)
)
vlanTrunkPortEntry.registerAugmentions(
    ("CISCO-STP-EXTENSIONS-MIB",
     "stpxPreferredVlansEntry")
)
stpxPreferredVlansEntry.setIndexNames(*vlanTrunkPortEntry.getIndexNames())
dot1dStpPortEntry.registerAugmentions(
    ("CISCO-STP-EXTENSIONS-MIB",
     "stpxLongStpPortPathCostEntry")
)
stpxLongStpPortPathCostEntry.setIndexNames(*dot1dStpPortEntry.getIndexNames())
vtpVlanEntry.registerAugmentions(
    ("CISCO-STP-EXTENSIONS-MIB",
     "stpxVlanMISTPInstMapEntry")
)
stpxVlanMISTPInstMapEntry.setIndexNames(*vtpVlanEntry.getIndexNames())
vtpVlanEditEntry.registerAugmentions(
    ("CISCO-STP-EXTENSIONS-MIB",
     "stpxVlanMISTPInstMapEditEntry")
)
stpxVlanMISTPInstMapEditEntry.setIndexNames(*vtpVlanEditEntry.getIndexNames())
vlanTrunkPortEntry.registerAugmentions(
    ("CISCO-STP-EXTENSIONS-MIB",
     "stpxPreferredMISTPInstancesEntry")
)
stpxPreferredMISTPInstancesEntry.setIndexNames(*vlanTrunkPortEntry.getIndexNames())
vlanTrunkPortEntry.registerAugmentions(
    ("CISCO-STP-EXTENSIONS-MIB",
     "stpxPreferredMSTInstancesEntry")
)
stpxPreferredMSTInstancesEntry.setIndexNames(*vlanTrunkPortEntry.getIndexNames())

# Managed Objects groups

stpxUplinkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 1)
)
stpxUplinkGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkFastEnabled"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkFastTransitions"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkStationLearningGenRate"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkStationLearningFrames"))
)
if mibBuilder.loadTexts:
    stpxUplinkGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxUplinkGroup.setDescription("A collection of objects for managing the UplinkFast capability.")

stpxPreferredVlansGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 2)
)
stpxPreferredVlansGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansMap")
)
if mibBuilder.loadTexts:
    stpxPreferredVlansGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxPreferredVlansGroup.setDescription("A collection of objects for indicating preferred VLANs.")

stpxSstpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 3)
)
stpxSstpGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxInconsistentState")
)
if mibBuilder.loadTexts:
    stpxSstpGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSstpGroup.setDescription("A collection of objects to support Cisco's Shared Spanning Tree Protocol (SSTP).")

stpxBackboneGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 5)
)
stpxBackboneGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneFastEnabled"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneFastInInferiorBPDUs"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneFastInRLQRequestPDUs"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneFastInRLQResponsePDUs"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneFastOutRLQRequestPDUs"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneFastOutRLQResponsePDUs"))
)
if mibBuilder.loadTexts:
    stpxBackboneGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxBackboneGroup.setDescription("A collection of objects for managing the BackboneFast capability.")

stpxRootGuardGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 6)
)
stpxRootGuardGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardConfigEnabled"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyState"))
)
if mibBuilder.loadTexts:
    stpxRootGuardGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxRootGuardGroup.setDescription("A collection of objects to support root guard capabilities.")

stpx4kVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 8)
)
stpx4kVlanGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansMap2k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansMap3k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansMap4k"))
)
if mibBuilder.loadTexts:
    stpx4kVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpx4kVlanGroup.setDescription("A collection of objects providing information for VLANS with VlanIndex from 1024 to 4095.")

stpxSpanningTreeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 9)
)
stpxSpanningTreeGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeType")
)
if mibBuilder.loadTexts:
    stpxSpanningTreeGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSpanningTreeGroup.setDescription("An object selecting what kind of spanning tree protocol.")

stpxMISTPGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 10)
)
stpxMISTPGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPInstanceNumber"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPInstanceEnable"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxVlanMISTPInstMapInstIndex"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxVlanMISTPInstMapEditInstIndex"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredMISTPInstancesMap"))
)
if mibBuilder.loadTexts:
    stpxMISTPGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPGroup.setDescription("A collection objects managing the information of MISTP feature.")

stpxLongPathCostModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 11)
)
stpxLongPathCostModeGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreePathCostMode"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongStpPortPathCost"))
)
if mibBuilder.loadTexts:
    stpxLongPathCostModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxLongPathCostModeGroup.setDescription("A collection objects managing the information of spanning tree path cost in 32 bits value.")

stpxPVSTVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 12)
)
stpxPVSTVlanGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanEnable")
)
if mibBuilder.loadTexts:
    stpxPVSTVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxPVSTVlanGroup.setDescription("A collection of objects managing the information of Spanning Tree PVST+ protocol VLAN configuration.")

stpxMISTPGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 13)
)
stpxMISTPGroup2.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPInstanceVlansMapped"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPInstanceVlansMapped2k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPInstanceVlansMapped3k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPInstanceVlansMapped4k"))
)
if mibBuilder.loadTexts:
    stpxMISTPGroup2.setStatus("current")
if mibBuilder.loadTexts:
    stpxMISTPGroup2.setDescription("A collection objects managing the information of MISTP instances to VLAN mapping with the range of VlanIndex up to 4095.")

stpxLoopGuardGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 14)
)
stpxLoopGuardGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardConfigEnabled"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyState"))
)
if mibBuilder.loadTexts:
    stpxLoopGuardGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxLoopGuardGroup.setDescription("A collection of objects to support LoopGuard capabilities.")

stpxFastStartGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 16)
)
stpxFastStartGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartBpduGuardEnable"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartBpduFilterEnable"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartPortEnable"))
)
if mibBuilder.loadTexts:
    stpxFastStartGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxFastStartGroup.setDescription("A collection of objects to support Spanning Tree Port Fast Start feature.")

stpxBpduSkewingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 17)
)
stpxBpduSkewingGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingDetectionEnable"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingLastSkewDuration"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingWorstSkewDuration"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingWorstSkewTime"))
)
if mibBuilder.loadTexts:
    stpxBpduSkewingGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxBpduSkewingGroup.setDescription("This is an optional group with a collection of objects to support Spanning Tree BPDU Skewing feature.")

stpxFastStartGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 18)
)
stpxFastStartGroup2.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartBpduGuardEnable"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartBpduFilterEnable"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartPortMode"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGlobalDefaultMode"))
)
if mibBuilder.loadTexts:
    stpxFastStartGroup2.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartGroup2.setDescription("An optional group with a collection of objects to support Fast Start global default mode on the device.")

stpxLoopGuardGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 19)
)
stpxLoopGuardGroup2.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyState"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardConfigMode"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGlobalDefaultMode"))
)
if mibBuilder.loadTexts:
    stpxLoopGuardGroup2.setStatus("current")
if mibBuilder.loadTexts:
    stpxLoopGuardGroup2.setDescription("An optional group with a collection of objects to support Loop Guard global default mode on the device.")

stpxMSTGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 20)
)
stpxMSTGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxMSTMaxInstanceNumber"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionName"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionRevision"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceVlansMapped"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceVlansMapped2k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceVlansMapped3k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceVlansMapped4k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceRemainingHopCount"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditBufferStatus"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditBufferOperation"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditName"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditRevision"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceEditVlansMap"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceEditVlansMap2k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceEditVlansMap3k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceEditVlansMap4k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTPortAdminLinkType"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTPortOperLinkType"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTPortProtocolMigration"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTPortStatus"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTPortRoleValue"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTMaxHopCount"))
)
if mibBuilder.loadTexts:
    stpxMSTGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTGroup.setDescription("An optional group with a collection of objects to support Multiple Spanning Tree Protocol on the device.")

stpxPreferredMSTInstancesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 21)
)
stpxPreferredMSTInstancesGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredMSTInstancesMap")
)
if mibBuilder.loadTexts:
    stpxPreferredMSTInstancesGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxPreferredMSTInstancesGroup.setDescription("An optional group with a collection of objects to support Preferred MST Instance Map feature for Multiple Spanning Tree Protocol on the device.")

stpxFastStartGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 22)
)
stpxFastStartGroup3.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartPortBpduGuardMode"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartPortBpduFilterMode"))
)
if mibBuilder.loadTexts:
    stpxFastStartGroup3.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartGroup3.setDescription("An optional group with a collection of objects to support per port Bpdu Guard and Bpdu Filter mode configuration on the device.")

stpxUplinkGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 23)
)
stpxUplinkGroup2.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkFastOperEnabled")
)
if mibBuilder.loadTexts:
    stpxUplinkGroup2.setStatus("current")
if mibBuilder.loadTexts:
    stpxUplinkGroup2.setDescription("An optional group with a collection of objects to manage the UplinkFast capability.")

stpxBackboneGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 24)
)
stpxBackboneGroup2.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneFastOperEnabled")
)
if mibBuilder.loadTexts:
    stpxBackboneGroup2.setStatus("current")
if mibBuilder.loadTexts:
    stpxBackboneGroup2.setDescription("An optional group with a collection of objects to manage the BackboneFast capability.")

stpxMSTGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 25)
)
stpxMSTGroup2.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxMSTMaxInstanceNumber"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionName"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionRevision"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceVlansMapped"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceVlansMapped2k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceVlansMapped3k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceVlansMapped4k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceRemainingHopCount"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditBufferStatus"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditBufferOperation"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditName"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditRevision"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceEditVlansMap"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceEditVlansMap2k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceEditVlansMap3k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTInstanceEditVlansMap4k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTPortStatus"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTMaxHopCount"))
)
if mibBuilder.loadTexts:
    stpxMSTGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTGroup2.setDescription("An optional group with a collection of objects to support Multiple Spanning Tree Protocol on the device.")

stpxRSTPGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 26)
)
stpxRSTPGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPPortAdminLinkType"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPPortOperLinkType"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPPortProtocolMigration"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPPortRoleValue"))
)
if mibBuilder.loadTexts:
    stpxRSTPGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPGroup.setDescription("An optional group with a collection of objects to support Rapid Spanning Tree Protocol on the device.")

stpxRPVSTGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 27)
)
stpxRPVSTGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTPortStatus")
)
if mibBuilder.loadTexts:
    stpxRPVSTGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxRPVSTGroup.setDescription("An optional group with a collection of objects to support Rapid PVST+ on the device.")

stpxExtendedSysIDGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 28)
)
stpxExtendedSysIDGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxExtendedSysIDAdminEnabled"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxExtendedSysIDOperEnabled"))
)
if mibBuilder.loadTexts:
    stpxExtendedSysIDGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxExtendedSysIDGroup.setDescription("A collection of objects to manage the Extended System ID capability.")

stpxNotificationEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 29)
)
stpxNotificationEnableGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationEnable")
)
if mibBuilder.loadTexts:
    stpxNotificationEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxNotificationEnableGroup.setDescription("A collection of objects providing control on the generation of Spanning Tree notifications.")

stpxFastStartOperModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 30)
)
stpxFastStartOperModeGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartOperMode")
)
if mibBuilder.loadTexts:
    stpxFastStartOperModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxFastStartOperModeGroup.setDescription("A collection of objects providing Spanning Tree Port Fast Start Operatioanl information on a port.")

stpxMSTGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 31)
)
stpxMSTGroup3.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionName"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditBufferStatus"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditBufferOperation"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditName"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTMaxHopCount"))
)
if mibBuilder.loadTexts:
    stpxMSTGroup3.setStatus("deprecated")
if mibBuilder.loadTexts:
    stpxMSTGroup3.setDescription("A collection of objects providing support for Multiple Spanning Tree Protocol on the device.")

stpxSMSTGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 32)
)
stpxSMSTGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTMaxInstances"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTMaxInstanceID"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTRegionRevision"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTRegionEditRevision"))
)
if mibBuilder.loadTexts:
    stpxSMSTGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTGroup.setDescription("A collection of objects providing support for IEEE MST on the device.")

stpxSMSTInstanceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 33)
)
stpxSMSTInstanceGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceVlansMapped1k2k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceVlansMapped3k4k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceRemainingHopCount"))
)
if mibBuilder.loadTexts:
    stpxSMSTInstanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceGroup.setDescription("A collection of objects providing support for MST instance information for IEEE MST on the device.")

stpxSMSTInstanceEditGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 34)
)
stpxSMSTInstanceEditGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceEditVlansMap1k2k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceEditVlansMap3k4k"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceEditRowStatus"))
)
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceEditGroup.setDescription("A collection of objects providing support for MST instance edit information for IEEE MST on the device.")

stpxSMSTPortStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 35)
)
stpxSMSTPortStatusGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortStatus")
)
if mibBuilder.loadTexts:
    stpxSMSTPortStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortStatusGroup.setDescription("A collection of objects providing support for port status information for MST Protocol on the device.")

stpxSMSTPortHelloTimeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 36)
)
stpxSMSTPortHelloTimeGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortAdminHelloTime"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortConfigedHelloTime"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortOperHelloTime"))
)
if mibBuilder.loadTexts:
    stpxSMSTPortHelloTimeGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortHelloTimeGroup.setDescription("A collection of objects providing support for per port hello time information for IEEE MST on the device.")

stpxSMSTInstanceCISTGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 37)
)
stpxSMSTInstanceCISTGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceCISTRegionalRoot"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceCISTIntRootCost"))
)
if mibBuilder.loadTexts:
    stpxSMSTInstanceCISTGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTInstanceCISTGroup.setDescription("A collection of objects providing information about Common and Internal Spanning Tree (CIST) for IEEE MST on the device.")

stpxPathCostOperModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 38)
)
stpxPathCostOperModeGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreePathCostOperMode")
)
if mibBuilder.loadTexts:
    stpxPathCostOperModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxPathCostOperModeGroup.setDescription("A collection of objects providing information about operational spanning tree path cost mode.")

stpxRSTPTransmitHoldCountGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 39)
)
stpxRSTPTransmitHoldCountGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPTransmitHoldCount")
)
if mibBuilder.loadTexts:
    stpxRSTPTransmitHoldCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxRSTPTransmitHoldCountGroup.setDescription("A collection of objects providing information for configuration of transmit hold count for Rapid Spanning Tree Protocol.")

stpxSMSTPortMSTModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 40)
)
stpxSMSTPortMSTModeGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortAdminMSTMode"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortOperMSTMode"))
)
if mibBuilder.loadTexts:
    stpxSMSTPortMSTModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTPortMSTModeGroup.setDescription("A collection of objects providing information for port MST mode configuration on the device.")

stpxSMSTMaxHopCountGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 41)
)
stpxSMSTMaxHopCountGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTMaxHopCount")
)
if mibBuilder.loadTexts:
    stpxSMSTMaxHopCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTMaxHopCountGroup.setDescription("A collection of objects providing information for configuration of IEEE MST maximum hop count.")

stpxSMSTConfigDigestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 42)
)
stpxSMSTConfigDigestGroup.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTConfigDigest"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTConfigPreStandardDigest"))
)
if mibBuilder.loadTexts:
    stpxSMSTConfigDigestGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxSMSTConfigDigestGroup.setDescription("A collection of objects providing information for MST configuration digests on the device.")

stpxMSTGroup4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 43)
)
stpxMSTGroup4.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionName"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditBufferStatus"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditBufferOperation"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTRegionEditName"))
)
if mibBuilder.loadTexts:
    stpxMSTGroup4.setStatus("current")
if mibBuilder.loadTexts:
    stpxMSTGroup4.setDescription("A collection of objects providing support for Multiple Spanning Tree Protocol on the device.")

stpxL2GatewayDomainIdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 44)
)
stpxL2GatewayDomainIdGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxL2GatewayDomainId")
)
if mibBuilder.loadTexts:
    stpxL2GatewayDomainIdGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxL2GatewayDomainIdGroup.setDescription("A collection of objects providing information for layer2 gateway spanning tree domain identifier on the device.")

stpxMSTInconsistencyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 45)
)
stpxMSTInconsistencyGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxMstInconsistencyState")
)
if mibBuilder.loadTexts:
    stpxMSTInconsistencyGroup.setStatus("current")
if mibBuilder.loadTexts:
    stpxMSTInconsistencyGroup.setDescription("A collection of objects providing inconsistency information for Multiple Spanning Tree Protocol on the device.")


# Notification objects

stpxInconsistencyUpdate = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 2, 0, 1)
)
stpxInconsistencyUpdate.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxInconsistentState")
)
if mibBuilder.loadTexts:
    stpxInconsistencyUpdate.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stpxInconsistencyUpdate.setDescription("A stpxInconsistencyUpdate notification is sent by a bridge when an instance of stpxInconsistentState is created or destroyed. That is, when an inconsistency is discovered in the VLAN's Spanning Tree for a particular port, or when such an inconsistency disappears. Note that the trap is not sent if the port transitions between different types of inconsistency. The stpxInconsistentState value indicates the type of inconsistency which now exists/no longer exists for the relevant VLAN on the relevant port.")

stpxRootInconsistencyUpdate = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 2, 0, 2)
)
stpxRootInconsistencyUpdate.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyState"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeType"))
)
if mibBuilder.loadTexts:
    stpxRootInconsistencyUpdate.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stpxRootInconsistencyUpdate.setDescription("A stpxRootInconsistencyUpdate notification is sent by a bridge when an instance of stpxRootInconsistencyState is created or destroyed. That is, when an root-inconsistency is discovered in the VLAN's or instance's Spanning Tree for a particular port, or when such an root-inconsistency disappears. For creation, the value of stpxRootInconsistencyState in the notification is true(1); for deletion, the value is false(2). The object value of stpxSpanningTreeType indicates which Spanning Tree protocol is running when an instance of stpxRootInconsistencyState is created or destroyed.")

stpxLoopInconsistencyUpdate = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 2, 0, 3)
)
stpxLoopInconsistencyUpdate.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyState"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeType"))
)
if mibBuilder.loadTexts:
    stpxLoopInconsistencyUpdate.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stpxLoopInconsistencyUpdate.setDescription("A stpxLoopInconsistencyUpdate notification is sent by a bridge when an instance of stpxLoopInconsistencyState is created or destroyed. That is, when an loop-inconsistency is discovered in the VLAN's or instance's Spanning Tree for a particular port, or when such an loop-inconsistency disappears. For creation, the value of stpxLoopInconsistencyState in the notification is true(1); for deletion, the value is false(2). The object value of stpxSpanningTreeType indicates which Spanning Tree protocol is running when an instance of stpxLoopInconsistencyState is created or destroyed.")

stpxMstInconsistencyUpdate = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 2, 0, 4)
)
stpxMstInconsistencyUpdate.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxMstInconsistencyState")
)
if mibBuilder.loadTexts:
    stpxMstInconsistencyUpdate.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stpxMstInconsistencyUpdate.setDescription("A stpxMstInconsistencyUpdate notification is sent by a bridge when an instance of stpxMstInconsistencyState is created or destroyed. That is, when an type-inconsistency is discovered in instance's Spanning Tree for a particular port, or when such a type-inconsistency disappears. Note that the trap is not sent if the port transitions between different types of inconsistency. The stpxMstInconsistentState value indicates the type of inconsistency which now exists/no longer exists for the relevant instance on the relevant port.")


# Notifications groups

stpxNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 4)
)
stpxNotificationsGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxInconsistencyUpdate")
)
if mibBuilder.loadTexts:
    stpxNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stpxNotificationsGroup.setDescription("The notifications which a STP extension implementation is required to implement.")

stpxRootInconsistencyNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 7)
)
stpxRootInconsistencyNotificationsGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyUpdate")
)
if mibBuilder.loadTexts:
    stpxRootInconsistencyNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stpxRootInconsistencyNotificationsGroup.setDescription("The notifications which a STP root guard implementation is required to implement.")

stpxLoopInconsistencyNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 15)
)
stpxLoopInconsistencyNotificationsGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyUpdate")
)
if mibBuilder.loadTexts:
    stpxLoopInconsistencyNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stpxLoopInconsistencyNotificationsGroup.setDescription("The notifications which a STP LoopGuard implementation is required to implement.")

stpxMSTNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 2, 46)
)
stpxMSTNotificationGroup.setObjects(
    ("CISCO-STP-EXTENSIONS-MIB", "stpxMstInconsistencyUpdate")
)
if mibBuilder.loadTexts:
    stpxMSTNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stpxMSTNotificationGroup.setDescription("A collection of notifications for Multiple Spanning Tree Protocol on the device.")


# Agent capabilities


# Module compliance

stpxMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 1)
)
stpxMIBCompliance.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 2)
)
stpxMIBCompliance2.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance2.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 3)
)
stpxMIBCompliance3.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance3.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 4)
)
stpxMIBCompliance4.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance4.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 5)
)
stpxMIBCompliance5.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance5.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 6)
)
stpxMIBCompliance6.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSstpGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredMSTInstancesGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance6.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 7)
)
stpxMIBCompliance7.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSstpGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredMSTInstancesGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance7.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 8)
)
stpxMIBCompliance8.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSstpGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredMSTInstancesGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxExtendedSysIDGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationEnableGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartOperModeGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance8.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 9)
)
stpxMIBCompliance9.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSstpGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxExtendedSysIDGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationEnableGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartOperModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceEditGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortStatusGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortHelloTimeGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance9.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 10)
)
stpxMIBCompliance10.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSstpGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxExtendedSysIDGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationEnableGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartOperModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceEditGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortStatusGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortHelloTimeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceCISTGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance10.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance10.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance11 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 11)
)
stpxMIBCompliance11.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSstpGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxExtendedSysIDGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationEnableGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartOperModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceEditGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortStatusGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortHelloTimeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceCISTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPathCostOperModeGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance11.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance11.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance12 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 12)
)
stpxMIBCompliance12.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSstpGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPTransmitHoldCountGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxExtendedSysIDGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationEnableGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartOperModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTGroup4"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTMaxHopCountGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceEditGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortStatusGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortHelloTimeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceCISTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPathCostOperModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortMSTModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTConfigDigestGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance12.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance12.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")

stpxMIBCompliance13 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 82, 3, 1, 13)
)
stpxMIBCompliance13.setObjects(
      *(("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSstpGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPreferredVlansGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootGuardGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRootInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpx4kVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSpanningTreeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLongPathCostModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPVSTVlanGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMISTPGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopInconsistencyNotificationsGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBpduSkewingGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxLoopGuardGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartGroup3"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxUplinkGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxBackboneGroup2"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRSTPTransmitHoldCountGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxRPVSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxExtendedSysIDGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxNotificationEnableGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxFastStartOperModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxMSTGroup4"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTMaxHopCountGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceEditGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortStatusGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortHelloTimeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTInstanceCISTGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxPathCostOperModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTPortMSTModeGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxSMSTConfigDigestGroup"),
        ("CISCO-STP-EXTENSIONS-MIB", "stpxL2GatewayDomainIdGroup"))
)
if mibBuilder.loadTexts:
    stpxMIBCompliance13.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stpxMIBCompliance13.setDescription("The compliance statement for entities which implement Cisco STP Extensions MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-STP-EXTENSIONS-MIB",
    **{"StpxMSTConfigurationDigest": StpxMSTConfigurationDigest,
       "ciscoStpExtensionsMIB": ciscoStpExtensionsMIB,
       "stpxObjects": stpxObjects,
       "stpxUplinkFastObjects": stpxUplinkFastObjects,
       "stpxUplinkFastEnabled": stpxUplinkFastEnabled,
       "stpxUplinkFastTransitions": stpxUplinkFastTransitions,
       "stpxUplinkStationLearningGenRate": stpxUplinkStationLearningGenRate,
       "stpxUplinkStationLearningFrames": stpxUplinkStationLearningFrames,
       "stpxUplinkFastOperEnabled": stpxUplinkFastOperEnabled,
       "stpxVlanObjects": stpxVlanObjects,
       "stpxPreferredVlansTable": stpxPreferredVlansTable,
       "stpxPreferredVlansEntry": stpxPreferredVlansEntry,
       "stpxPreferredVlansMap": stpxPreferredVlansMap,
       "stpxPreferredVlansMap2k": stpxPreferredVlansMap2k,
       "stpxPreferredVlansMap3k": stpxPreferredVlansMap3k,
       "stpxPreferredVlansMap4k": stpxPreferredVlansMap4k,
       "stpxPVSTVlanTable": stpxPVSTVlanTable,
       "stpxPVSTVlanEntry": stpxPVSTVlanEntry,
       "stpxPVSTVlanIndex": stpxPVSTVlanIndex,
       "stpxPVSTVlanEnable": stpxPVSTVlanEnable,
       "stpxInconsistencyObjects": stpxInconsistencyObjects,
       "stpxInconsistencyTable": stpxInconsistencyTable,
       "stpxInconsistencyEntry": stpxInconsistencyEntry,
       "stpxVlanIndex": stpxVlanIndex,
       "stpxPortIndex": stpxPortIndex,
       "stpxInconsistentState": stpxInconsistentState,
       "stpxMstInconsistencyTable": stpxMstInconsistencyTable,
       "stpxMstInconsistencyEntry": stpxMstInconsistencyEntry,
       "stpxMstInconsistencyIndex": stpxMstInconsistencyIndex,
       "stpxMstInconsistencyPortIndex": stpxMstInconsistencyPortIndex,
       "stpxMstInconsistencyState": stpxMstInconsistencyState,
       "stpxBackboneFastObjects": stpxBackboneFastObjects,
       "stpxBackboneFastEnabled": stpxBackboneFastEnabled,
       "stpxBackboneFastInInferiorBPDUs": stpxBackboneFastInInferiorBPDUs,
       "stpxBackboneFastInRLQRequestPDUs": stpxBackboneFastInRLQRequestPDUs,
       "stpxBackboneFastInRLQResponsePDUs": stpxBackboneFastInRLQResponsePDUs,
       "stpxBackboneFastOutRLQRequestPDUs": stpxBackboneFastOutRLQRequestPDUs,
       "stpxBackboneFastOutRLQResponsePDUs": stpxBackboneFastOutRLQResponsePDUs,
       "stpxBackboneFastOperEnabled": stpxBackboneFastOperEnabled,
       "stpxRootGuardObjects": stpxRootGuardObjects,
       "stpxRootGuardConfigTable": stpxRootGuardConfigTable,
       "stpxRootGuardConfigEntry": stpxRootGuardConfigEntry,
       "stpxRootGuardConfigPortIndex": stpxRootGuardConfigPortIndex,
       "stpxRootGuardConfigEnabled": stpxRootGuardConfigEnabled,
       "stpxRootInconsistencyTable": stpxRootInconsistencyTable,
       "stpxRootInconsistencyEntry": stpxRootInconsistencyEntry,
       "stpxRootInconsistencyIndex": stpxRootInconsistencyIndex,
       "stpxRootInconsistencyPortIndex": stpxRootInconsistencyPortIndex,
       "stpxRootInconsistencyState": stpxRootInconsistencyState,
       "stpxSpanningTreeObjects": stpxSpanningTreeObjects,
       "stpxSpanningTreeType": stpxSpanningTreeType,
       "stpxSpanningTreePathCostMode": stpxSpanningTreePathCostMode,
       "stpxLongStpPortPathCostTable": stpxLongStpPortPathCostTable,
       "stpxLongStpPortPathCostEntry": stpxLongStpPortPathCostEntry,
       "stpxLongStpPortPathCost": stpxLongStpPortPathCost,
       "stpxExtendedSysIDAdminEnabled": stpxExtendedSysIDAdminEnabled,
       "stpxExtendedSysIDOperEnabled": stpxExtendedSysIDOperEnabled,
       "stpxNotificationEnable": stpxNotificationEnable,
       "stpxSpanningTreePathCostOperMode": stpxSpanningTreePathCostOperMode,
       "stpxMISTPObjects": stpxMISTPObjects,
       "stpxMISTPInstanceNumber": stpxMISTPInstanceNumber,
       "stpxMISTPInstanceTable": stpxMISTPInstanceTable,
       "stpxMISTPInstanceEntry": stpxMISTPInstanceEntry,
       "stpxMISTPInstanceIndex": stpxMISTPInstanceIndex,
       "stpxMISTPInstanceEnable": stpxMISTPInstanceEnable,
       "stpxMISTPInstanceVlansMapped": stpxMISTPInstanceVlansMapped,
       "stpxMISTPInstanceVlansMapped2k": stpxMISTPInstanceVlansMapped2k,
       "stpxMISTPInstanceVlansMapped3k": stpxMISTPInstanceVlansMapped3k,
       "stpxMISTPInstanceVlansMapped4k": stpxMISTPInstanceVlansMapped4k,
       "stpxVlanMISTPInstMapTable": stpxVlanMISTPInstMapTable,
       "stpxVlanMISTPInstMapEntry": stpxVlanMISTPInstMapEntry,
       "stpxVlanMISTPInstMapInstIndex": stpxVlanMISTPInstMapInstIndex,
       "stpxVlanMISTPInstMapEditTable": stpxVlanMISTPInstMapEditTable,
       "stpxVlanMISTPInstMapEditEntry": stpxVlanMISTPInstMapEditEntry,
       "stpxVlanMISTPInstMapEditInstIndex": stpxVlanMISTPInstMapEditInstIndex,
       "stpxPreferredMISTPInstancesTable": stpxPreferredMISTPInstancesTable,
       "stpxPreferredMISTPInstancesEntry": stpxPreferredMISTPInstancesEntry,
       "stpxPreferredMISTPInstancesMap": stpxPreferredMISTPInstancesMap,
       "stpxLoopGuardObjects": stpxLoopGuardObjects,
       "stpxLoopGuardConfigTable": stpxLoopGuardConfigTable,
       "stpxLoopGuardConfigEntry": stpxLoopGuardConfigEntry,
       "stpxLoopGuardConfigPortIndex": stpxLoopGuardConfigPortIndex,
       "stpxLoopGuardConfigEnabled": stpxLoopGuardConfigEnabled,
       "stpxLoopGuardConfigMode": stpxLoopGuardConfigMode,
       "stpxLoopInconsistencyTable": stpxLoopInconsistencyTable,
       "stpxLoopInconsistencyEntry": stpxLoopInconsistencyEntry,
       "stpxLoopInconsistencyIndex": stpxLoopInconsistencyIndex,
       "stpxLoopInconsistencyPortIndex": stpxLoopInconsistencyPortIndex,
       "stpxLoopInconsistencyState": stpxLoopInconsistencyState,
       "stpxLoopGuardGlobalDefaultMode": stpxLoopGuardGlobalDefaultMode,
       "stpxFastStartObjects": stpxFastStartObjects,
       "stpxFastStartBpduGuardEnable": stpxFastStartBpduGuardEnable,
       "stpxFastStartBpduFilterEnable": stpxFastStartBpduFilterEnable,
       "stpxFastStartPortTable": stpxFastStartPortTable,
       "stpxFastStartPortEntry": stpxFastStartPortEntry,
       "stpxFastStartPortIndex": stpxFastStartPortIndex,
       "stpxFastStartPortEnable": stpxFastStartPortEnable,
       "stpxFastStartPortMode": stpxFastStartPortMode,
       "stpxFastStartPortBpduGuardMode": stpxFastStartPortBpduGuardMode,
       "stpxFastStartPortBpduFilterMode": stpxFastStartPortBpduFilterMode,
       "stpxFastStartGlobalDefaultMode": stpxFastStartGlobalDefaultMode,
       "stpxFastStartOperModeTable": stpxFastStartOperModeTable,
       "stpxFastStartOperModeEntry": stpxFastStartOperModeEntry,
       "stpxFastStartOperModeInstIndex": stpxFastStartOperModeInstIndex,
       "stpxFastStartOperModePortIndex": stpxFastStartOperModePortIndex,
       "stpxFastStartOperMode": stpxFastStartOperMode,
       "stpxBpduSkewingObjects": stpxBpduSkewingObjects,
       "stpxBpduSkewingDetectionEnable": stpxBpduSkewingDetectionEnable,
       "stpxBpduSkewingTable": stpxBpduSkewingTable,
       "stpxBpduSkewingEntry": stpxBpduSkewingEntry,
       "stpxBpduSkewingInstanceIndex": stpxBpduSkewingInstanceIndex,
       "stpxBpduSkewingPortIndex": stpxBpduSkewingPortIndex,
       "stpxBpduSkewingLastSkewDuration": stpxBpduSkewingLastSkewDuration,
       "stpxBpduSkewingWorstSkewDuration": stpxBpduSkewingWorstSkewDuration,
       "stpxBpduSkewingWorstSkewTime": stpxBpduSkewingWorstSkewTime,
       "stpxMSTObjects": stpxMSTObjects,
       "stpxMSTMaxInstanceNumber": stpxMSTMaxInstanceNumber,
       "stpxMSTRegionName": stpxMSTRegionName,
       "stpxMSTRegionRevision": stpxMSTRegionRevision,
       "stpxMSTInstanceTable": stpxMSTInstanceTable,
       "stpxMSTInstanceEntry": stpxMSTInstanceEntry,
       "stpxMSTInstanceIndex": stpxMSTInstanceIndex,
       "stpxMSTInstanceVlansMapped": stpxMSTInstanceVlansMapped,
       "stpxMSTInstanceVlansMapped2k": stpxMSTInstanceVlansMapped2k,
       "stpxMSTInstanceVlansMapped3k": stpxMSTInstanceVlansMapped3k,
       "stpxMSTInstanceVlansMapped4k": stpxMSTInstanceVlansMapped4k,
       "stpxMSTInstanceRemainingHopCount": stpxMSTInstanceRemainingHopCount,
       "stpxMSTRegionEditBufferStatus": stpxMSTRegionEditBufferStatus,
       "stpxMSTRegionEditBufferOperation": stpxMSTRegionEditBufferOperation,
       "stpxMSTRegionEditName": stpxMSTRegionEditName,
       "stpxMSTRegionEditRevision": stpxMSTRegionEditRevision,
       "stpxMSTInstanceEditTable": stpxMSTInstanceEditTable,
       "stpxMSTInstanceEditEntry": stpxMSTInstanceEditEntry,
       "stpxMSTInstanceEditIndex": stpxMSTInstanceEditIndex,
       "stpxMSTInstanceEditVlansMap": stpxMSTInstanceEditVlansMap,
       "stpxMSTInstanceEditVlansMap2k": stpxMSTInstanceEditVlansMap2k,
       "stpxMSTInstanceEditVlansMap3k": stpxMSTInstanceEditVlansMap3k,
       "stpxMSTInstanceEditVlansMap4k": stpxMSTInstanceEditVlansMap4k,
       "stpxPreferredMSTInstancesTable": stpxPreferredMSTInstancesTable,
       "stpxPreferredMSTInstancesEntry": stpxPreferredMSTInstancesEntry,
       "stpxPreferredMSTInstancesMap": stpxPreferredMSTInstancesMap,
       "stpxMSTPortTable": stpxMSTPortTable,
       "stpxMSTPortEntry": stpxMSTPortEntry,
       "stpxMSTPortIndex": stpxMSTPortIndex,
       "stpxMSTPortAdminLinkType": stpxMSTPortAdminLinkType,
       "stpxMSTPortOperLinkType": stpxMSTPortOperLinkType,
       "stpxMSTPortProtocolMigration": stpxMSTPortProtocolMigration,
       "stpxMSTPortStatus": stpxMSTPortStatus,
       "stpxMSTPortRoleTable": stpxMSTPortRoleTable,
       "stpxMSTPortRoleEntry": stpxMSTPortRoleEntry,
       "stpxMSTPortRoleInstanceIndex": stpxMSTPortRoleInstanceIndex,
       "stpxMSTPortRolePortIndex": stpxMSTPortRolePortIndex,
       "stpxMSTPortRoleValue": stpxMSTPortRoleValue,
       "stpxMSTMaxHopCount": stpxMSTMaxHopCount,
       "stpxRSTPObjects": stpxRSTPObjects,
       "stpxRSTPPortTable": stpxRSTPPortTable,
       "stpxRSTPPortEntry": stpxRSTPPortEntry,
       "stpxRSTPPortIndex": stpxRSTPPortIndex,
       "stpxRSTPPortAdminLinkType": stpxRSTPPortAdminLinkType,
       "stpxRSTPPortOperLinkType": stpxRSTPPortOperLinkType,
       "stpxRSTPPortProtocolMigration": stpxRSTPPortProtocolMigration,
       "stpxRSTPPortRoleTable": stpxRSTPPortRoleTable,
       "stpxRSTPPortRoleEntry": stpxRSTPPortRoleEntry,
       "stpxRSTPPortRoleInstanceIndex": stpxRSTPPortRoleInstanceIndex,
       "stpxRSTPPortRolePortIndex": stpxRSTPPortRolePortIndex,
       "stpxRSTPPortRoleValue": stpxRSTPPortRoleValue,
       "stpxRSTPTransmitHoldCount": stpxRSTPTransmitHoldCount,
       "stpxRPVSTObjects": stpxRPVSTObjects,
       "stpxRPVSTPortTable": stpxRPVSTPortTable,
       "stpxRPVSTPortEntry": stpxRPVSTPortEntry,
       "stpxRPVSTPortVlanIndex": stpxRPVSTPortVlanIndex,
       "stpxRPVSTPortIndex": stpxRPVSTPortIndex,
       "stpxRPVSTPortStatus": stpxRPVSTPortStatus,
       "stpxSMSTObjects": stpxSMSTObjects,
       "stpxSMSTMaxInstances": stpxSMSTMaxInstances,
       "stpxSMSTMaxInstanceID": stpxSMSTMaxInstanceID,
       "stpxSMSTRegionRevision": stpxSMSTRegionRevision,
       "stpxSMSTRegionEditRevision": stpxSMSTRegionEditRevision,
       "stpxSMSTInstanceTable": stpxSMSTInstanceTable,
       "stpxSMSTInstanceEntry": stpxSMSTInstanceEntry,
       "stpxSMSTInstanceIndex": stpxSMSTInstanceIndex,
       "stpxSMSTInstanceVlansMapped1k2k": stpxSMSTInstanceVlansMapped1k2k,
       "stpxSMSTInstanceVlansMapped3k4k": stpxSMSTInstanceVlansMapped3k4k,
       "stpxSMSTInstanceRemainingHopCount": stpxSMSTInstanceRemainingHopCount,
       "stpxSMSTInstanceCISTRegionalRoot": stpxSMSTInstanceCISTRegionalRoot,
       "stpxSMSTInstanceCISTIntRootCost": stpxSMSTInstanceCISTIntRootCost,
       "stpxSMSTInstanceEditTable": stpxSMSTInstanceEditTable,
       "stpxSMSTInstanceEditEntry": stpxSMSTInstanceEditEntry,
       "stpxSMSTInstanceEditIndex": stpxSMSTInstanceEditIndex,
       "stpxSMSTInstanceEditVlansMap1k2k": stpxSMSTInstanceEditVlansMap1k2k,
       "stpxSMSTInstanceEditVlansMap3k4k": stpxSMSTInstanceEditVlansMap3k4k,
       "stpxSMSTInstanceEditRowStatus": stpxSMSTInstanceEditRowStatus,
       "stpxSMSTPortTable": stpxSMSTPortTable,
       "stpxSMSTPortEntry": stpxSMSTPortEntry,
       "stpxSMSTPortIndex": stpxSMSTPortIndex,
       "stpxSMSTPortStatus": stpxSMSTPortStatus,
       "stpxSMSTPortAdminHelloTime": stpxSMSTPortAdminHelloTime,
       "stpxSMSTPortConfigedHelloTime": stpxSMSTPortConfigedHelloTime,
       "stpxSMSTPortOperHelloTime": stpxSMSTPortOperHelloTime,
       "stpxSMSTPortAdminMSTMode": stpxSMSTPortAdminMSTMode,
       "stpxSMSTPortOperMSTMode": stpxSMSTPortOperMSTMode,
       "stpxSMSTMaxHopCount": stpxSMSTMaxHopCount,
       "stpxSMSTConfigDigest": stpxSMSTConfigDigest,
       "stpxSMSTConfigPreStandardDigest": stpxSMSTConfigPreStandardDigest,
       "stpxL2GatewayObjects": stpxL2GatewayObjects,
       "stpxL2GatewayDomainId": stpxL2GatewayDomainId,
       "stpxNotifications": stpxNotifications,
       "stpxNotificationsPrefix": stpxNotificationsPrefix,
       "stpxInconsistencyUpdate": stpxInconsistencyUpdate,
       "stpxRootInconsistencyUpdate": stpxRootInconsistencyUpdate,
       "stpxLoopInconsistencyUpdate": stpxLoopInconsistencyUpdate,
       "stpxMstInconsistencyUpdate": stpxMstInconsistencyUpdate,
       "stpxMIBConformance": stpxMIBConformance,
       "stpxMIBCompliances": stpxMIBCompliances,
       "stpxMIBCompliance": stpxMIBCompliance,
       "stpxMIBCompliance2": stpxMIBCompliance2,
       "stpxMIBCompliance3": stpxMIBCompliance3,
       "stpxMIBCompliance4": stpxMIBCompliance4,
       "stpxMIBCompliance5": stpxMIBCompliance5,
       "stpxMIBCompliance6": stpxMIBCompliance6,
       "stpxMIBCompliance7": stpxMIBCompliance7,
       "stpxMIBCompliance8": stpxMIBCompliance8,
       "stpxMIBCompliance9": stpxMIBCompliance9,
       "stpxMIBCompliance10": stpxMIBCompliance10,
       "stpxMIBCompliance11": stpxMIBCompliance11,
       "stpxMIBCompliance12": stpxMIBCompliance12,
       "stpxMIBCompliance13": stpxMIBCompliance13,
       "stpxMIBGroups": stpxMIBGroups,
       "stpxUplinkGroup": stpxUplinkGroup,
       "stpxPreferredVlansGroup": stpxPreferredVlansGroup,
       "stpxSstpGroup": stpxSstpGroup,
       "stpxNotificationsGroup": stpxNotificationsGroup,
       "stpxBackboneGroup": stpxBackboneGroup,
       "stpxRootGuardGroup": stpxRootGuardGroup,
       "stpxRootInconsistencyNotificationsGroup": stpxRootInconsistencyNotificationsGroup,
       "stpx4kVlanGroup": stpx4kVlanGroup,
       "stpxSpanningTreeGroup": stpxSpanningTreeGroup,
       "stpxMISTPGroup": stpxMISTPGroup,
       "stpxLongPathCostModeGroup": stpxLongPathCostModeGroup,
       "stpxPVSTVlanGroup": stpxPVSTVlanGroup,
       "stpxMISTPGroup2": stpxMISTPGroup2,
       "stpxLoopGuardGroup": stpxLoopGuardGroup,
       "stpxLoopInconsistencyNotificationsGroup": stpxLoopInconsistencyNotificationsGroup,
       "stpxFastStartGroup": stpxFastStartGroup,
       "stpxBpduSkewingGroup": stpxBpduSkewingGroup,
       "stpxFastStartGroup2": stpxFastStartGroup2,
       "stpxLoopGuardGroup2": stpxLoopGuardGroup2,
       "stpxMSTGroup": stpxMSTGroup,
       "stpxPreferredMSTInstancesGroup": stpxPreferredMSTInstancesGroup,
       "stpxFastStartGroup3": stpxFastStartGroup3,
       "stpxUplinkGroup2": stpxUplinkGroup2,
       "stpxBackboneGroup2": stpxBackboneGroup2,
       "stpxMSTGroup2": stpxMSTGroup2,
       "stpxRSTPGroup": stpxRSTPGroup,
       "stpxRPVSTGroup": stpxRPVSTGroup,
       "stpxExtendedSysIDGroup": stpxExtendedSysIDGroup,
       "stpxNotificationEnableGroup": stpxNotificationEnableGroup,
       "stpxFastStartOperModeGroup": stpxFastStartOperModeGroup,
       "stpxMSTGroup3": stpxMSTGroup3,
       "stpxSMSTGroup": stpxSMSTGroup,
       "stpxSMSTInstanceGroup": stpxSMSTInstanceGroup,
       "stpxSMSTInstanceEditGroup": stpxSMSTInstanceEditGroup,
       "stpxSMSTPortStatusGroup": stpxSMSTPortStatusGroup,
       "stpxSMSTPortHelloTimeGroup": stpxSMSTPortHelloTimeGroup,
       "stpxSMSTInstanceCISTGroup": stpxSMSTInstanceCISTGroup,
       "stpxPathCostOperModeGroup": stpxPathCostOperModeGroup,
       "stpxRSTPTransmitHoldCountGroup": stpxRSTPTransmitHoldCountGroup,
       "stpxSMSTPortMSTModeGroup": stpxSMSTPortMSTModeGroup,
       "stpxSMSTMaxHopCountGroup": stpxSMSTMaxHopCountGroup,
       "stpxSMSTConfigDigestGroup": stpxSMSTConfigDigestGroup,
       "stpxMSTGroup4": stpxMSTGroup4,
       "stpxL2GatewayDomainIdGroup": stpxL2GatewayDomainIdGroup,
       "stpxMSTInconsistencyGroup": stpxMSTInconsistencyGroup,
       "stpxMSTNotificationGroup": stpxMSTNotificationGroup}
)
