# SNMP MIB module (CISCO-MGX82XX-MODULE-RSRC-PART-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX82XX-MODULE-RSRC-PART-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:44 2026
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

(cardGeneric,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "cardGeneric")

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

ciscoMgx82xxModuleRsrcPartMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 73)
)
if mibBuilder.loadTexts:
    ciscoMgx82xxModuleRsrcPartMIB.setRevisions(
        ("2003-04-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMgx82xxModuleRsrcPartMIB.setLastUpdated("200304180000Z")
if mibBuilder.loadTexts:
    ciscoMgx82xxModuleRsrcPartMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMgx82xxModuleRsrcPartMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMgx82xxModuleRsrcPartMIB.setDescription("The MIB module to configure the resource partition on service modules(cards) supported in MGX82xx and MGX88xx products. This MIB is supported in following Service Modules: AUSM (ATM UNI Service Module) CESM (Circuit Emulation Service Module) FRSM (Frame Relay Service Module) VISM (Voice Interworking Service Module) PXM1 (Processor Switch Module) Terminlogies used: LCN : Logical Connection Number. GLCN : Global LCN. Controller - Software ( and possibly hardware) which manages topology and network resources. This performs source routing for ent-to-end SVCs, including general call acceptance GCAC, setup calls with other controllers. PNNI and MPLS are examples for the Controller.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CardResourcePartition_ObjectIdentity = ObjectIdentity
cardResourcePartition = _CardResourcePartition_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 2, 9)
)


class _CardLcnPartitionType_Type(Integer32):
    """Custom type cardLcnPartitionType based on Integer32"""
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
        *(("noPartition", 1),
          ("controllerBased", 2),
          ("portControllerBased", 3))
    )


_CardLcnPartitionType_Type.__name__ = "Integer32"
_CardLcnPartitionType_Object = MibScalar
cardLcnPartitionType = _CardLcnPartitionType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 2, 9, 1),
    _CardLcnPartitionType_Type()
)
cardLcnPartitionType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cardLcnPartitionType.setStatus("current")
if mibBuilder.loadTexts:
    cardLcnPartitionType.setDescription("This object specifies the type of partition on LCN: The possible values are: noPartition(1): all controllers compete for the totoal (G)LCNs limited by the card controllerBased(2): the total number of (G)LCNs available to each controller is fixed but no reservation on each port. The number for each controller is specified in the cardResPartGrpTable. portControllerBased(3): a certain number of (G)LCNs available on each port for each controller is reserved, it is specified in the port resouce partition table. NOTE: This object has to be configured before adding any connections. Once a connection is added, this object cannot be changed until all of the connections are deleted.")
_CardResPartGrpTable_Object = MibTable
cardResPartGrpTable = _CardResPartGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 2, 9, 2)
)
if mibBuilder.loadTexts:
    cardResPartGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cardResPartGrpTable.setDescription("This table contains the configuration of all the resource partition(s) that are on the card level, such as (G)LCN (if the object cardLcnPartitionType is configured as controller-based, if not, there is no need to configure this table since it'll be useless).")
_CardResPartGrpEntry_Object = MibTableRow
cardResPartGrpEntry = _CardResPartGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 2, 9, 2, 1)
)
cardResPartGrpEntry.setIndexNames(
    (0, "CISCO-MGX82XX-MODULE-RSRC-PART-MIB", "cardResPartCtrlrNum"),
)
if mibBuilder.loadTexts:
    cardResPartGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cardResPartGrpEntry.setDescription("An entry in the table. Each entry contains number of LCNs available.")


class _CardResPartCtrlrNum_Type(Integer32):
    """Custom type cardResPartCtrlrNum based on Integer32"""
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


_CardResPartCtrlrNum_Type.__name__ = "Integer32"
_CardResPartCtrlrNum_Object = MibTableColumn
cardResPartCtrlrNum = _CardResPartCtrlrNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 2, 9, 2, 1, 1),
    _CardResPartCtrlrNum_Type()
)
cardResPartCtrlrNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cardResPartCtrlrNum.setStatus("current")
if mibBuilder.loadTexts:
    cardResPartCtrlrNum.setDescription("This object identifies the controller managing the partition. par(1) - Portable Auto Route(PAR). This is a VSI Master controller implementing Cisco Proprietary protocol for network routing and topology in a Network containing only Cisco Switches. pnni(2) - Private Network-to-Network Interface (PNNI) controller. The PNNI protocol is used between private ATM Switches and between groups of ATM switches. This protocol is defined for distributing topology information between switches and clusters of switches. tag(3) - Label(tag) Switch Controller(TSC).The LSC Implements MPLS (Multi Protocol Label Switching) protocol. The LSC is a router which is capable of controlling the operation of a separate ATM switch so that the two of them together function as a single ATM-LSR (ATM Label Switch Router). The LSC controls the operation of the ATM Switch using a 'Switch Control Protocol', which allows the LSC to setup and remove cross-connects on the ATM switch, to discover the configuration and capabilities of the controlled switch, and to gather statistics from the controlled switch.")


class _CardResPartRowStatus_Type(Integer32):
    """Custom type cardResPartRowStatus based on Integer32"""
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


_CardResPartRowStatus_Type.__name__ = "Integer32"
_CardResPartRowStatus_Object = MibTableColumn
cardResPartRowStatus = _CardResPartRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 2, 9, 2, 1, 2),
    _CardResPartRowStatus_Type()
)
cardResPartRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cardResPartRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cardResPartRowStatus.setDescription("This object is used for adding/modifying the entries in the table.")


class _CardResPartNumOfLcnAvail_Type(Integer32):
    """Custom type cardResPartNumOfLcnAvail based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CardResPartNumOfLcnAvail_Type.__name__ = "Integer32"
_CardResPartNumOfLcnAvail_Object = MibTableColumn
cardResPartNumOfLcnAvail = _CardResPartNumOfLcnAvail_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 2, 9, 2, 1, 3),
    _CardResPartNumOfLcnAvail_Type()
)
cardResPartNumOfLcnAvail.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cardResPartNumOfLcnAvail.setStatus("current")
if mibBuilder.loadTexts:
    cardResPartNumOfLcnAvail.setDescription("This object is configured to reserve the number of (G)LCNs for one controller on a SM card, it can be used on any port but the total number of connections added on all of the ports for that particular controller cannot exceed this number.")
_CmmRsrcPartMIBConformance_ObjectIdentity = ObjectIdentity
cmmRsrcPartMIBConformance = _CmmRsrcPartMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 73, 2)
)
_CmmRsrcPartMIBCompliances_ObjectIdentity = ObjectIdentity
cmmRsrcPartMIBCompliances = _CmmRsrcPartMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 73, 2, 1)
)
_CmmRsrcPartMIBGroups_ObjectIdentity = ObjectIdentity
cmmRsrcPartMIBGroups = _CmmRsrcPartMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 73, 2, 2)
)

# Managed Objects groups

cmmRsrcPartGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 73, 2, 2, 1)
)
cmmRsrcPartGroup.setObjects(
      *(("CISCO-MGX82XX-MODULE-RSRC-PART-MIB", "cardLcnPartitionType"),
        ("CISCO-MGX82XX-MODULE-RSRC-PART-MIB", "cardResPartCtrlrNum"),
        ("CISCO-MGX82XX-MODULE-RSRC-PART-MIB", "cardResPartRowStatus"),
        ("CISCO-MGX82XX-MODULE-RSRC-PART-MIB", "cardResPartNumOfLcnAvail"))
)
if mibBuilder.loadTexts:
    cmmRsrcPartGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmRsrcPartGroup.setDescription("A collection of objects providing the resource partition configuration information in service modules.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmmRsrcPartCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 73, 2, 1, 1)
)
cmmRsrcPartCompliance.setObjects(
    ("CISCO-MGX82XX-MODULE-RSRC-PART-MIB", "cmmRsrcPartGroup")
)
if mibBuilder.loadTexts:
    cmmRsrcPartCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmmRsrcPartCompliance.setDescription("The compliance statement for entities which implement the Frame Relay Resource Partition MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX82XX-MODULE-RSRC-PART-MIB",
    **{"cardResourcePartition": cardResourcePartition,
       "cardLcnPartitionType": cardLcnPartitionType,
       "cardResPartGrpTable": cardResPartGrpTable,
       "cardResPartGrpEntry": cardResPartGrpEntry,
       "cardResPartCtrlrNum": cardResPartCtrlrNum,
       "cardResPartRowStatus": cardResPartRowStatus,
       "cardResPartNumOfLcnAvail": cardResPartNumOfLcnAvail,
       "ciscoMgx82xxModuleRsrcPartMIB": ciscoMgx82xxModuleRsrcPartMIB,
       "cmmRsrcPartMIBConformance": cmmRsrcPartMIBConformance,
       "cmmRsrcPartMIBCompliances": cmmRsrcPartMIBCompliances,
       "cmmRsrcPartCompliance": cmmRsrcPartCompliance,
       "cmmRsrcPartMIBGroups": cmmRsrcPartMIBGroups,
       "cmmRsrcPartGroup": cmmRsrcPartGroup}
)
