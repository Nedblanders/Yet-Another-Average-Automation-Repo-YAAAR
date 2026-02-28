# SNMP MIB module (CISCO-MGX82XX-RPM-RSRC-PART-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX82XX-RPM-RSRC-PART-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:52 2026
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

(rpmInterface,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "rpmInterface")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoMgx82xxRpmRsrcPartMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 61)
)
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmRsrcPartMIB.setRevisions(
        ("2002-09-17 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmRsrcPartMIB.setLastUpdated("200209170000Z")
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmRsrcPartMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmRsrcPartMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmRsrcPartMIB.setDescription("The MIB module to manage resource partition objects. A resource partition is configured on a RPM subinterface. An administrator can partition connection related resources like VPI, VCI ranges, bandwidth and total amount of available connection entries in the switch through these MIB tables.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_RpmIfCnfResPart_ObjectIdentity = ObjectIdentity
rpmIfCnfResPart = _RpmIfCnfResPart_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2)
)
_RpmIfCnfRscPartTable_Object = MibTable
rpmIfCnfRscPartTable = _RpmIfCnfRscPartTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1)
)
if mibBuilder.loadTexts:
    rpmIfCnfRscPartTable.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfCnfRscPartTable.setDescription("The table is for RPM interface resource partition.")
_RpmIfCnfRscPartEntry_Object = MibTableRow
rpmIfCnfRscPartEntry = _RpmIfCnfRscPartEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1)
)
rpmIfCnfRscPartEntry.setIndexNames(
    (0, "CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscSlotNum"),
    (0, "CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPartIfNum"),
    (0, "CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPartCtrlrNum"),
)
if mibBuilder.loadTexts:
    rpmIfCnfRscPartEntry.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfCnfRscPartEntry.setDescription("An entry for resource partition configuration on a logical interface. A resource partition need to be configured before connections(or connection endpoints) can be added to the interface.")


class _RpmIfRscSlotNum_Type(Integer32):
    """Custom type rpmIfRscSlotNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_RpmIfRscSlotNum_Type.__name__ = "Integer32"
_RpmIfRscSlotNum_Object = MibTableColumn
rpmIfRscSlotNum = _RpmIfRscSlotNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 1),
    _RpmIfRscSlotNum_Type()
)
rpmIfRscSlotNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscSlotNum.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscSlotNum.setDescription("This object identifies the slot number of the RPM card in MGX shelf.")


class _RpmIfRscPartIfNum_Type(Integer32):
    """Custom type rpmIfRscPartIfNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_RpmIfRscPartIfNum_Type.__name__ = "Integer32"
_RpmIfRscPartIfNum_Object = MibTableColumn
rpmIfRscPartIfNum = _RpmIfRscPartIfNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 2),
    _RpmIfRscPartIfNum_Type()
)
rpmIfRscPartIfNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPartIfNum.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPartIfNum.setDescription("This is backplane interface number. Currently there is only one interface and value 1 is the only value supported.")


class _RpmIfRscPartCtrlrNum_Type(Integer32):
    """Custom type rpmIfRscPartCtrlrNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("par", 1),
          ("pnni", 2),
          ("tag", 3))
    )


_RpmIfRscPartCtrlrNum_Type.__name__ = "Integer32"
_RpmIfRscPartCtrlrNum_Object = MibTableColumn
rpmIfRscPartCtrlrNum = _RpmIfRscPartCtrlrNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 3),
    _RpmIfRscPartCtrlrNum_Type()
)
rpmIfRscPartCtrlrNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPartCtrlrNum.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPartCtrlrNum.setDescription("This object identifies the type of the controller which owns the resource partition. par(1) : Portable Auto Route Controller. This is a controller software implementing Cisco Proprietary protocol for network routing and topology. pnni(2): Private Network-to-Network Interface(PNNI) controller. This is a controller implementing ATM Forum PNNI protocol for routing. tag(3) : Tag Switching(MPLS) controller. This is a controller supporting MPLS protocol.")


class _RpmIfRscPrtRowStatus_Type(Integer32):
    """Custom type rpmIfRscPrtRowStatus based on Integer32"""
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
        *(("add", 1),
          ("del", 2),
          ("mod", 3))
    )


_RpmIfRscPrtRowStatus_Type.__name__ = "Integer32"
_RpmIfRscPrtRowStatus_Object = MibTableColumn
rpmIfRscPrtRowStatus = _RpmIfRscPrtRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 4),
    _RpmIfRscPrtRowStatus_Type()
)
rpmIfRscPrtRowStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPrtRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPrtRowStatus.setDescription("This object contains the information on whether subinterface exists or being modified. add(1) : sub-interface exists del(2) : sub-interface deleted mod(2) : sub-interface being modified")


class _RpmIfRscPrtIngrPctBandwidth_Type(Integer32):
    """Custom type rpmIfRscPrtIngrPctBandwidth based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_RpmIfRscPrtIngrPctBandwidth_Type.__name__ = "Integer32"
_RpmIfRscPrtIngrPctBandwidth_Object = MibTableColumn
rpmIfRscPrtIngrPctBandwidth = _RpmIfRscPrtIngrPctBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 5),
    _RpmIfRscPrtIngrPctBandwidth_Type()
)
rpmIfRscPrtIngrPctBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPrtIngrPctBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPrtIngrPctBandwidth.setDescription("The percentage of logical interface bandwidth.")


class _RpmIfRscPrtEgrPctBandwidth_Type(Integer32):
    """Custom type rpmIfRscPrtEgrPctBandwidth based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_RpmIfRscPrtEgrPctBandwidth_Type.__name__ = "Integer32"
_RpmIfRscPrtEgrPctBandwidth_Object = MibTableColumn
rpmIfRscPrtEgrPctBandwidth = _RpmIfRscPrtEgrPctBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 6),
    _RpmIfRscPrtEgrPctBandwidth_Type()
)
rpmIfRscPrtEgrPctBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPrtEgrPctBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPrtEgrPctBandwidth.setDescription("The percentage of logical interface bandwidth.")


class _RpmIfRscPrtVpiLow_Type(Integer32):
    """Custom type rpmIfRscPrtVpiLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_RpmIfRscPrtVpiLow_Type.__name__ = "Integer32"
_RpmIfRscPrtVpiLow_Object = MibTableColumn
rpmIfRscPrtVpiLow = _RpmIfRscPrtVpiLow_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 7),
    _RpmIfRscPrtVpiLow_Type()
)
rpmIfRscPrtVpiLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPrtVpiLow.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPrtVpiLow.setDescription("The beginning of the VPI range reserved for this partition.")


class _RpmIfRscPrtVpiHigh_Type(Integer32):
    """Custom type rpmIfRscPrtVpiHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_RpmIfRscPrtVpiHigh_Type.__name__ = "Integer32"
_RpmIfRscPrtVpiHigh_Object = MibTableColumn
rpmIfRscPrtVpiHigh = _RpmIfRscPrtVpiHigh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 8),
    _RpmIfRscPrtVpiHigh_Type()
)
rpmIfRscPrtVpiHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPrtVpiHigh.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPrtVpiHigh.setDescription("The end of the VPI range reserved for this partition.")


class _RpmIfRscPrtVciLow_Type(Integer32):
    """Custom type rpmIfRscPrtVciLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RpmIfRscPrtVciLow_Type.__name__ = "Integer32"
_RpmIfRscPrtVciLow_Object = MibTableColumn
rpmIfRscPrtVciLow = _RpmIfRscPrtVciLow_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 9),
    _RpmIfRscPrtVciLow_Type()
)
rpmIfRscPrtVciLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPrtVciLow.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPrtVciLow.setDescription("The beginning of the VCI range reserved for this partition. This field is only valid for logical interfaces configured with a single VPI.")


class _RpmIfRscPrtVciHigh_Type(Integer32):
    """Custom type rpmIfRscPrtVciHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RpmIfRscPrtVciHigh_Type.__name__ = "Integer32"
_RpmIfRscPrtVciHigh_Object = MibTableColumn
rpmIfRscPrtVciHigh = _RpmIfRscPrtVciHigh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 10),
    _RpmIfRscPrtVciHigh_Type()
)
rpmIfRscPrtVciHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPrtVciHigh.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPrtVciHigh.setDescription("The end of the VCI range reserved for this partition. This field is only valid for logical interfaces configured with a single VPI.")


class _RpmIfRscPrtMaxChans_Type(Integer32):
    """Custom type rpmIfRscPrtMaxChans based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4047),
    )


_RpmIfRscPrtMaxChans_Type.__name__ = "Integer32"
_RpmIfRscPrtMaxChans_Object = MibTableColumn
rpmIfRscPrtMaxChans = _RpmIfRscPrtMaxChans_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 9, 2, 1, 1, 11),
    _RpmIfRscPrtMaxChans_Type()
)
rpmIfRscPrtMaxChans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmIfRscPrtMaxChans.setStatus("current")
if mibBuilder.loadTexts:
    rpmIfRscPrtMaxChans.setDescription("This represents maximum number of channels(connections) that are available to the controller.")
_CmrRsrcPartMIBConformance_ObjectIdentity = ObjectIdentity
cmrRsrcPartMIBConformance = _CmrRsrcPartMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 61, 3)
)
_CmrRsrcPartMIBCompliances_ObjectIdentity = ObjectIdentity
cmrRsrcPartMIBCompliances = _CmrRsrcPartMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 61, 3, 1)
)
_CmrRsrcPartMIBGroups_ObjectIdentity = ObjectIdentity
cmrRsrcPartMIBGroups = _CmrRsrcPartMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 61, 3, 2)
)

# Managed Objects groups

cmrRsrcPartMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 61, 3, 2, 1)
)
cmrRsrcPartMIBGroup.setObjects(
      *(("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscSlotNum"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPartIfNum"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPartCtrlrNum"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPrtRowStatus"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPrtIngrPctBandwidth"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPrtEgrPctBandwidth"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPrtVpiLow"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPrtVpiHigh"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPrtVciLow"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPrtVciHigh"),
        ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "rpmIfRscPrtMaxChans"))
)
if mibBuilder.loadTexts:
    cmrRsrcPartMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmrRsrcPartMIBGroup.setDescription("The collection of objects related to configuration of Resource partition.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmrRsrcPartMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 61, 3, 1, 1)
)
cmrRsrcPartMIBCompliance.setObjects(
    ("CISCO-MGX82XX-RPM-RSRC-PART-MIB", "cmrRsrcPartMIBGroup")
)
if mibBuilder.loadTexts:
    cmrRsrcPartMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmrRsrcPartMIBCompliance.setDescription("The Compliance statement for Resource partition management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX82XX-RPM-RSRC-PART-MIB",
    **{"rpmIfCnfResPart": rpmIfCnfResPart,
       "rpmIfCnfRscPartTable": rpmIfCnfRscPartTable,
       "rpmIfCnfRscPartEntry": rpmIfCnfRscPartEntry,
       "rpmIfRscSlotNum": rpmIfRscSlotNum,
       "rpmIfRscPartIfNum": rpmIfRscPartIfNum,
       "rpmIfRscPartCtrlrNum": rpmIfRscPartCtrlrNum,
       "rpmIfRscPrtRowStatus": rpmIfRscPrtRowStatus,
       "rpmIfRscPrtIngrPctBandwidth": rpmIfRscPrtIngrPctBandwidth,
       "rpmIfRscPrtEgrPctBandwidth": rpmIfRscPrtEgrPctBandwidth,
       "rpmIfRscPrtVpiLow": rpmIfRscPrtVpiLow,
       "rpmIfRscPrtVpiHigh": rpmIfRscPrtVpiHigh,
       "rpmIfRscPrtVciLow": rpmIfRscPrtVciLow,
       "rpmIfRscPrtVciHigh": rpmIfRscPrtVciHigh,
       "rpmIfRscPrtMaxChans": rpmIfRscPrtMaxChans,
       "ciscoMgx82xxRpmRsrcPartMIB": ciscoMgx82xxRpmRsrcPartMIB,
       "cmrRsrcPartMIBConformance": cmrRsrcPartMIBConformance,
       "cmrRsrcPartMIBCompliances": cmrRsrcPartMIBCompliances,
       "cmrRsrcPartMIBCompliance": cmrRsrcPartMIBCompliance,
       "cmrRsrcPartMIBGroups": cmrRsrcPartMIBGroups,
       "cmrRsrcPartMIBGroup": cmrRsrcPartMIBGroup}
)
