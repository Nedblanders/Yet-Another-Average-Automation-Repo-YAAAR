# SNMP MIB module (CISCO-ATM-VIRTUAL-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-VIRTUAL-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:47 2026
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

(AtmVpIdentifier,) = mibBuilder.importSymbols(
    "ATM-TC-MIB",
    "AtmVpIdentifier")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoAtmVirtualIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 129)
)
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfMIB.setRevisions(
        ("2002-10-11 00:00",
         "2002-05-07 00:00",
         "2001-09-03 00:00",
         "2000-08-11 00:00",
         "2000-01-14 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfMIB.setLastUpdated("200210110000Z")
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfMIB.setDescription("The MIB module to manage ATM Virtual interface objects. ATM virtual interfaces are configured on a physical line.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAtmVirtualIfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmVirtualIfMIBObjects = _CiscoAtmVirtualIfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1)
)
_CaviConfig_ObjectIdentity = ObjectIdentity
caviConfig = _CaviConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1)
)
_CaviTable_Object = MibTable
caviTable = _CaviTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1)
)
if mibBuilder.loadTexts:
    caviTable.setStatus("current")
if mibBuilder.loadTexts:
    caviTable.setDescription("This table is used for creating ATM virtual Interfaces. The ATM virtual interfaces are created on physical interfaces. For each entry created in this table, there will be an entry created in the ifTable with ifType atmVirtual(149). For each entry deleted from this table, the corresponding entry from ifTable will be deleted. The ifIndex value for ifType atmVirtual(149) is used for indexing to atmInterfaceConfTable for getting information on a ATM virtual interface.")
_CaviEntry_Object = MibTableRow
caviEntry = _CaviEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1)
)
caviEntry.setIndexNames(
    (0, "CISCO-ATM-VIRTUAL-IF-MIB", "caviIndex"),
)
if mibBuilder.loadTexts:
    caviEntry.setStatus("current")
if mibBuilder.loadTexts:
    caviEntry.setDescription("An entry in the caviTable table for each ATM virtual interface. An entry in this table can only be created if values for all objects in a row are provided. The caviVpiNum object is applicable only to interfaces of caviIfType vnni (3) or vuni (4). The caviMinVpiNum and caviMaxVpiNum are applicable only to interfaces of caviIfType evuni(5) or evnni(6).")


class _CaviIndex_Type(Integer32):
    """Custom type caviIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CaviIndex_Type.__name__ = "Integer32"
_CaviIndex_Object = MibTableColumn
caviIndex = _CaviIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 1),
    _CaviIndex_Type()
)
caviIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caviIndex.setStatus("current")
if mibBuilder.loadTexts:
    caviIndex.setDescription("A unique value for the ATM virtual interface.")
_CaviPhyIfIndex_Type = InterfaceIndex
_CaviPhyIfIndex_Object = MibTableColumn
caviPhyIfIndex = _CaviPhyIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 2),
    _CaviPhyIfIndex_Type()
)
caviPhyIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caviPhyIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    caviPhyIfIndex.setDescription("This object identifies the interface number ( 'ifIndex' ) assigned to sonet(39),ds3(30),ds1(18),atmIma(107).")
_CaviViIfIndex_Type = InterfaceIndex
_CaviViIfIndex_Object = MibTableColumn
caviViIfIndex = _CaviViIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 3),
    _CaviViIfIndex_Type()
)
caviViIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviViIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    caviViIfIndex.setDescription("This object identifies the ATM virtual interface number ('ifIndex') assigned to this entry, and is used to identify corresponding rows in the IF-MIB. Note that re-inititalization of the management agent may cause a client's 'caviViIfIndex' to change.")
_CaviMinRate_Type = Unsigned32
_CaviMinRate_Object = MibTableColumn
caviMinRate = _CaviMinRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 4),
    _CaviMinRate_Type()
)
caviMinRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caviMinRate.setStatus("current")
if mibBuilder.loadTexts:
    caviMinRate.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    caviMinRate.setDescription("ATM virtual interface's guaranteed cell rate. This is the guaranteed bandwidth allocated for the interface. The sum of caviMinRate of all ATM virtual interfaces configured on a single physical line, must not exceed the bandwidth of the physical line. Creation of a row is rejected when the sum of caviMinRate of all existing ATM virtual interfaces exceeds the physical line bandwidth. The value of this object can't exceed the 'ifSpeed' or 'ifHighSpeed' value in ifTable for the associated 'caviPhyIfIndex'. ATM cell bandwidths for various physical lines are: OC192 line : 22605280 cells/sec OC48 line : 5651320 cells/sec OC12 line : 1412830 cells/sec OC3 line : 353207 cells/sec T3 line : 96000 cells/sec E3 line : 80000 cells/sec.")
_CaviMaxRate_Type = Unsigned32
_CaviMaxRate_Object = MibTableColumn
caviMaxRate = _CaviMaxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 5),
    _CaviMaxRate_Type()
)
caviMaxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caviMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    caviMaxRate.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    caviMaxRate.setDescription("ATM virtual interface's maximum cell rate. If bandwidth is available, the interface will be allocated bandwidth upto this value. The total bandwidth of connections configured over this interface cannot exceed this value. The value of this object can't exceed the 'ifSpeed' or 'ifHighSpeed' value in ifTable for the associated 'caviPhyIfIndex'. ATM cell bandwidths for various physical lines are: OC192 line : 22605280 cells/sec OC48 line : 5651320 cells/sec OC12 line : 1412830 cells/sec OC3 line : 353207 cells/sec T3 line : 96000 cells/sec E3 line : 80000 cells/sec.")


class _CaviFileId_Type(Unsigned32):
    """Custom type caviFileId based on Unsigned32"""
    defaultValue = 0


_CaviFileId_Type.__name__ = "Unsigned32"
_CaviFileId_Object = MibTableColumn
caviFileId = _CaviFileId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 6),
    _CaviFileId_Type()
)
caviFileId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caviFileId.setStatus("current")
if mibBuilder.loadTexts:
    caviFileId.setDescription("The ID of the file that holds module specific configuration parameters for this ATM virtual interface.")


class _CaviIfType_Type(Integer32):
    """Custom type caviIfType based on Integer32"""
    defaultValue = 1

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
        *(("uni", 1),
          ("nni", 2),
          ("vnni", 3),
          ("vuni", 4),
          ("evuni", 5),
          ("evnni", 6))
    )


_CaviIfType_Type.__name__ = "Integer32"
_CaviIfType_Object = MibTableColumn
caviIfType = _CaviIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 7),
    _CaviIfType_Type()
)
caviIfType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caviIfType.setStatus("current")
if mibBuilder.loadTexts:
    caviIfType.setDescription("This object reflects the type of ATM virtual interface that can be configured within a physical interface. The supported types of virtual interfaces and their description is shown below: uni : Only one virtual interface of uni type can be configured within a physical interface. The ATM cells used in this interface would use a 8 bit VPI and a 4 bit GFC. nni : Only one virtual interface of nni type can be configured within a physical interface.The ATM cells used in this interface would use a 12 bit VPI. vnni: Multiple virtual interfaces of vnni type can be configured within a physical interface. However, all cells sent on this interface belong to a single VPI (defined by caviVpiNum) and the cells use a 12 bit VPI. vuni: Multiple virtual interfaces of vuni type can be configured within a physical interface. However, all cells sent on this interface belong to a single VPI (defined by caviVpiNum) and the cells use a 8 bit VPI and a 4 bit GFC. evuni: Multiple virtual interfaces of evuni type can be configured within a physical interface. However, all cells sent on this interface belong to a range of VPI (defined by caviMinVpiNum & caviMaxVpiNum) and the cells use a 8 bit VPI and a 4 bit GFC. evnni: Multiple virtual interfaces of evuni type can be configured within a physical interface. However, all cells sent on this interface belong to a range of VPI (defined by caviMinVpiNum & caviMaxVpiNum) and the cells use a 12 bit VPI.")


class _CaviVpiNum_Type(AtmVpIdentifier):
    """Custom type caviVpiNum based on AtmVpIdentifier"""
    defaultValue = 0


_CaviVpiNum_Type.__name__ = "AtmVpIdentifier"
_CaviVpiNum_Object = MibTableColumn
caviVpiNum = _CaviVpiNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 8),
    _CaviVpiNum_Type()
)
caviVpiNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caviVpiNum.setStatus("current")
if mibBuilder.loadTexts:
    caviVpiNum.setDescription("This object is used when configuring ATM virtual interfaces of caviIftype vuni(4) or vnni (3). A non-zero value is required for vuni / vnni operation. The value set in this object for other type of caviIfTypes would be ignored by the agent. The GET operation on this object would return 0 for caviIfTypes other than vuni/vnni.")
_CaviRowStatus_Type = RowStatus
_CaviRowStatus_Object = MibTableColumn
caviRowStatus = _CaviRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 9),
    _CaviRowStatus_Type()
)
caviRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caviRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    caviRowStatus.setDescription("This object allows create and delete operations on caviTable entries. An entry is created in the table by setting this object to createAndGo(4). An entry is deleted from the table by setting this object to destroy(6). An entry in this table may be modified after creation.")


class _CaviMinVpiNum_Type(AtmVpIdentifier):
    """Custom type caviMinVpiNum based on AtmVpIdentifier"""
    defaultValue = 0


_CaviMinVpiNum_Type.__name__ = "AtmVpIdentifier"
_CaviMinVpiNum_Object = MibTableColumn
caviMinVpiNum = _CaviMinVpiNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 10),
    _CaviMinVpiNum_Type()
)
caviMinVpiNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caviMinVpiNum.setStatus("current")
if mibBuilder.loadTexts:
    caviMinVpiNum.setDescription("This object is mandatory while configuring this ATM virtual interface as caviIfType evuni(5) or evnni(6). The range of VPI accepted by the agent depends on caviIfType. The evuni accepts a range from 0 to 255, while the evnni accepts a range from 0 to 4095. The object specifies the minimum VPI for a evuni/evnni interface. The agent ignores a SET on this object for any interface other than a evuni/evnni. A GET operation for interfaces other than a evuni/evnni would always yield 0")
_CaviMaxVpiNum_Type = AtmVpIdentifier
_CaviMaxVpiNum_Object = MibTableColumn
caviMaxVpiNum = _CaviMaxVpiNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 1, 1, 1, 11),
    _CaviMaxVpiNum_Type()
)
caviMaxVpiNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    caviMaxVpiNum.setStatus("current")
if mibBuilder.loadTexts:
    caviMaxVpiNum.setDescription("This object is mandatory while configuring this ATM virtual interface as caviIfType evuni(5) or evnni(6). The range of VPI accepted by the agent depends on caviIfType. The evuni accepts a range from 0 to 255, while the evnni accepts a range from 0 to 4095. The agent rejects a SET on this object for any interface other than a evuni/evnni. A GET operation for interfaces other than a evuni/evnni would always yield 0")
_CaviStatistics_ObjectIdentity = ObjectIdentity
caviStatistics = _CaviStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2)
)
_CaviStatEgressTable_Object = MibTable
caviStatEgressTable = _CaviStatEgressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1)
)
if mibBuilder.loadTexts:
    caviStatEgressTable.setStatus("current")
if mibBuilder.loadTexts:
    caviStatEgressTable.setDescription("This table reflects real time statistics associated with each of the ATM virtual interfaces on the egress side. Ingress direction means coming from network into switch, Egress direction means going from switch into the network.")
_CaviStatEgressEntry_Object = MibTableRow
caviStatEgressEntry = _CaviStatEgressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1)
)
caviStatEgressEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    caviStatEgressEntry.setStatus("current")
if mibBuilder.loadTexts:
    caviStatEgressEntry.setDescription("An entry for egress ATM virtual interface statistics. In all the following descriptions, CLP-0 means Cell Loss Priority = 0, CLP-1 means Cell Loss Priority = 1. Statistics are being collected before and after the traffic management and policing device.")
_CaviEgrRcvClp0Cells_Type = Counter32
_CaviEgrRcvClp0Cells_Object = MibTableColumn
caviEgrRcvClp0Cells = _CaviEgrRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 1),
    _CaviEgrRcvClp0Cells_Type()
)
caviEgrRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrRcvClp0Cells.setDescription("The number of CLP-0 cells received from switch at the traffic management and policing device.")
_CaviEgrRcvClp1Cells_Type = Counter32
_CaviEgrRcvClp1Cells_Object = MibTableColumn
caviEgrRcvClp1Cells = _CaviEgrRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 2),
    _CaviEgrRcvClp1Cells_Type()
)
caviEgrRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrRcvClp1Cells.setDescription("The number of CLP-1 cells received from switch at the traffic management and policing device.")
_CaviEgrClp0DiscCells_Type = Counter32
_CaviEgrClp0DiscCells_Object = MibTableColumn
caviEgrClp0DiscCells = _CaviEgrClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 3),
    _CaviEgrClp0DiscCells_Type()
)
caviEgrClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrClp0DiscCells.setDescription("The number of CLP-0 cells discarded due to policing.")
_CaviEgrClp1DiscCells_Type = Counter32
_CaviEgrClp1DiscCells_Object = MibTableColumn
caviEgrClp1DiscCells = _CaviEgrClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 4),
    _CaviEgrClp1DiscCells_Type()
)
caviEgrClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrClp1DiscCells.setDescription("The number of CLP-1 cells discarded due to policing.")
_CaviEgrXmtClp0Cells_Type = Counter32
_CaviEgrXmtClp0Cells_Object = MibTableColumn
caviEgrXmtClp0Cells = _CaviEgrXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 5),
    _CaviEgrXmtClp0Cells_Type()
)
caviEgrXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrXmtClp0Cells.setDescription("The number of CLP-0 cells transmitted to the network after traffic management and policing.")
_CaviEgrXmtClp1Cells_Type = Counter32
_CaviEgrXmtClp1Cells_Object = MibTableColumn
caviEgrXmtClp1Cells = _CaviEgrXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 6),
    _CaviEgrXmtClp1Cells_Type()
)
caviEgrXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrXmtClp1Cells.setDescription("The number of CLP-1 cells transmitted to the network after traffic management and policing.")
_CaviEgrRcvOAMCells_Type = Counter32
_CaviEgrRcvOAMCells_Object = MibTableColumn
caviEgrRcvOAMCells = _CaviEgrRcvOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 7),
    _CaviEgrRcvOAMCells_Type()
)
caviEgrRcvOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrRcvOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrRcvOAMCells.setDescription("The number of OAM cells received from the switch at the traffic management and policing device.")
_CaviEgrRMCells_Type = Counter32
_CaviEgrRMCells_Object = MibTableColumn
caviEgrRMCells = _CaviEgrRMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 8),
    _CaviEgrRMCells_Type()
)
caviEgrRMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrRMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrRMCells.setDescription("The number of RM cells transmitted to the network from the switch.")
_CaviEgrXmtEFCICells_Type = Counter32
_CaviEgrXmtEFCICells_Object = MibTableColumn
caviEgrXmtEFCICells = _CaviEgrXmtEFCICells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 9),
    _CaviEgrXmtEFCICells_Type()
)
caviEgrXmtEFCICells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrXmtEFCICells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrXmtEFCICells.setDescription("The number of EFCI cells transmitted to the network after traffic management and policing.")
_CaviEgrRcvEFCICells_Type = Counter32
_CaviEgrRcvEFCICells_Object = MibTableColumn
caviEgrRcvEFCICells = _CaviEgrRcvEFCICells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 10),
    _CaviEgrRcvEFCICells_Type()
)
caviEgrRcvEFCICells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrRcvEFCICells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrRcvEFCICells.setDescription("The number of EFCI cells received from the switch at traffic management and policing device.")
_CaviEgrXmtOAMCells_Type = Counter32
_CaviEgrXmtOAMCells_Object = MibTableColumn
caviEgrXmtOAMCells = _CaviEgrXmtOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 11),
    _CaviEgrXmtOAMCells_Type()
)
caviEgrXmtOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgrXmtOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviEgrXmtOAMCells.setDescription("The number of OAM loopback cells transmitted to network after traffic management and policing.")
_CaviHEgrXmtClp0Cells_Type = Counter64
_CaviHEgrXmtClp0Cells_Object = MibTableColumn
caviHEgrXmtClp0Cells = _CaviHEgrXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 12),
    _CaviHEgrXmtClp0Cells_Type()
)
caviHEgrXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHEgrXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHEgrXmtClp0Cells.setDescription("The 64-bit version of caviEgrXmtClp0Cells.")
_CaviHEgrXmtClp1Cells_Type = Counter64
_CaviHEgrXmtClp1Cells_Object = MibTableColumn
caviHEgrXmtClp1Cells = _CaviHEgrXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 13),
    _CaviHEgrXmtClp1Cells_Type()
)
caviHEgrXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHEgrXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHEgrXmtClp1Cells.setDescription("The 64-bit version of caviEgrXmtClp1Cells.")
_CaviHighEgrRcvClp0Cells_Type = Counter32
_CaviHighEgrRcvClp0Cells_Object = MibTableColumn
caviHighEgrRcvClp0Cells = _CaviHighEgrRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 14),
    _CaviHighEgrRcvClp0Cells_Type()
)
caviHighEgrRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighEgrRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighEgrRcvClp0Cells.setDescription("The Upper 32 bit of the number of CLP-0 cells received from switch at the traffic management and policing device.")
_CaviHighEgrRcvClp1Cells_Type = Counter32
_CaviHighEgrRcvClp1Cells_Object = MibTableColumn
caviHighEgrRcvClp1Cells = _CaviHighEgrRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 15),
    _CaviHighEgrRcvClp1Cells_Type()
)
caviHighEgrRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighEgrRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighEgrRcvClp1Cells.setDescription("The Upper 32 bit of the number of CLP-1 cells received from switch at the traffic management and policing device.")
_CaviHighEgrClp0DiscCells_Type = Counter32
_CaviHighEgrClp0DiscCells_Object = MibTableColumn
caviHighEgrClp0DiscCells = _CaviHighEgrClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 16),
    _CaviHighEgrClp0DiscCells_Type()
)
caviHighEgrClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighEgrClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighEgrClp0DiscCells.setDescription("The Upper 32 bit of the number of CLP-0 cells discarded due to policing.")
_CaviHighEgrClp1DiscCells_Type = Counter32
_CaviHighEgrClp1DiscCells_Object = MibTableColumn
caviHighEgrClp1DiscCells = _CaviHighEgrClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 17),
    _CaviHighEgrClp1DiscCells_Type()
)
caviHighEgrClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighEgrClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighEgrClp1DiscCells.setDescription("The Upper 32 bit of the number of CLP-1 cells discarded due to policing.")
_CaviHighEgrXmtClp0Cells_Type = Counter32
_CaviHighEgrXmtClp0Cells_Object = MibTableColumn
caviHighEgrXmtClp0Cells = _CaviHighEgrXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 18),
    _CaviHighEgrXmtClp0Cells_Type()
)
caviHighEgrXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighEgrXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighEgrXmtClp0Cells.setDescription("The Upper 32 bit of the number of CLP-0 cells transmitted to the network after traffic management and policing.")
_CaviHighEgrXmtClp1Cells_Type = Counter32
_CaviHighEgrXmtClp1Cells_Object = MibTableColumn
caviHighEgrXmtClp1Cells = _CaviHighEgrXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 19),
    _CaviHighEgrXmtClp1Cells_Type()
)
caviHighEgrXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighEgrXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighEgrXmtClp1Cells.setDescription("The Upper 32 bit of the number of CLP-1 cells transmitted to the network after traffic management and policing.")
_CaviHEgrRcvClp0Cells_Type = Counter64
_CaviHEgrRcvClp0Cells_Object = MibTableColumn
caviHEgrRcvClp0Cells = _CaviHEgrRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 20),
    _CaviHEgrRcvClp0Cells_Type()
)
caviHEgrRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHEgrRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHEgrRcvClp0Cells.setDescription("The 64 bit version of the number of CLP-0 cells received from switch at the traffic management and policing device.")
_CaviHEgrRcvClp1Cells_Type = Counter64
_CaviHEgrRcvClp1Cells_Object = MibTableColumn
caviHEgrRcvClp1Cells = _CaviHEgrRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 21),
    _CaviHEgrRcvClp1Cells_Type()
)
caviHEgrRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHEgrRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHEgrRcvClp1Cells.setDescription("The 64 bit version of the number of CLP-1 cells received from switch at the traffic management and policing device.")
_CaviHEgrClp0DiscCells_Type = Counter64
_CaviHEgrClp0DiscCells_Object = MibTableColumn
caviHEgrClp0DiscCells = _CaviHEgrClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 22),
    _CaviHEgrClp0DiscCells_Type()
)
caviHEgrClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHEgrClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHEgrClp0DiscCells.setDescription("The 64 bit version of the number of CLP-0 cells discarded due to policing.")
_CaviHEgrClp1DiscCells_Type = Counter64
_CaviHEgrClp1DiscCells_Object = MibTableColumn
caviHEgrClp1DiscCells = _CaviHEgrClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 1, 1, 23),
    _CaviHEgrClp1DiscCells_Type()
)
caviHEgrClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHEgrClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHEgrClp1DiscCells.setDescription("The 64 bit version of the number of CLP-1 cells discarded due to policing.")
_CaviEgressIntervalTable_Object = MibTable
caviEgressIntervalTable = _CaviEgressIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2)
)
if mibBuilder.loadTexts:
    caviEgressIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    caviEgressIntervalTable.setDescription("This table reflects interval statistics associated with each of the ATM virtual interfaces in egress direction.")
_CaviEgressIntervalEntry_Object = MibTableRow
caviEgressIntervalEntry = _CaviEgressIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1)
)
caviEgressIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressIntervalNumber"),
)
if mibBuilder.loadTexts:
    caviEgressIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    caviEgressIntervalEntry.setDescription("An entry for egress ATM virtual interface interval statistics. In addition to the current 15-minute interval bucket, the previous 24 hours worth of 15-minute interval buckets are collected for each ATM virtual interface. Statistics are being collected before and after the traffic management and policing device, in egress direction.")


class _CaviEgressIntervalNumber_Type(Unsigned32):
    """Custom type caviEgressIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CaviEgressIntervalNumber_Type.__name__ = "Unsigned32"
_CaviEgressIntervalNumber_Object = MibTableColumn
caviEgressIntervalNumber = _CaviEgressIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 1),
    _CaviEgressIntervalNumber_Type()
)
caviEgressIntervalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviEgressIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    caviEgressIntervalNumber.setDescription("A number used to uniquely identify a ATM virtual interface's interval statistics. 0 is used to identify the current 15-minute interval. 1-96 identify the previous 24 hours of 15-minute interval buckets.")
_CaviIntEgrRcvClp0Cells_Type = Counter32
_CaviIntEgrRcvClp0Cells_Object = MibTableColumn
caviIntEgrRcvClp0Cells = _CaviIntEgrRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 2),
    _CaviIntEgrRcvClp0Cells_Type()
)
caviIntEgrRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrRcvClp0Cells.setDescription("The number of CLP-0 cells received from switch at the traffic management and policing device during a 15 minute interval.")
_CaviIntEgrRcvClp1Cells_Type = Counter32
_CaviIntEgrRcvClp1Cells_Object = MibTableColumn
caviIntEgrRcvClp1Cells = _CaviIntEgrRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 3),
    _CaviIntEgrRcvClp1Cells_Type()
)
caviIntEgrRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrRcvClp1Cells.setDescription("The number of CLP-1 cells received from switch at the traffic management and policing device during a 15 minute interval.")
_CaviIntEgrClp0DiscCells_Type = Counter32
_CaviIntEgrClp0DiscCells_Object = MibTableColumn
caviIntEgrClp0DiscCells = _CaviIntEgrClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 4),
    _CaviIntEgrClp0DiscCells_Type()
)
caviIntEgrClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrClp0DiscCells.setDescription("The number of CLP-0 cells discarded due to policing during a 15 minute interval.")
_CaviIntEgrClp1DiscCells_Type = Counter32
_CaviIntEgrClp1DiscCells_Object = MibTableColumn
caviIntEgrClp1DiscCells = _CaviIntEgrClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 5),
    _CaviIntEgrClp1DiscCells_Type()
)
caviIntEgrClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrClp1DiscCells.setDescription("The number of CLP-1 cells discarded due to policing during a 15 minute interval.")
_CaviIntEgrXmtClp0Cells_Type = Counter32
_CaviIntEgrXmtClp0Cells_Object = MibTableColumn
caviIntEgrXmtClp0Cells = _CaviIntEgrXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 6),
    _CaviIntEgrXmtClp0Cells_Type()
)
caviIntEgrXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrXmtClp0Cells.setDescription("The number of CLP-0 cells transmitted to the network after traffic management and policing during a 15 minute interval.")
_CaviIntEgrXmtClp1Cells_Type = Counter32
_CaviIntEgrXmtClp1Cells_Object = MibTableColumn
caviIntEgrXmtClp1Cells = _CaviIntEgrXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 7),
    _CaviIntEgrXmtClp1Cells_Type()
)
caviIntEgrXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrXmtClp1Cells.setDescription("The number of CLP-1 cells transmitted to the network after traffic management and policing during a 15 minute interval.")
_CaviIntEgrRcvOAMCells_Type = Counter32
_CaviIntEgrRcvOAMCells_Object = MibTableColumn
caviIntEgrRcvOAMCells = _CaviIntEgrRcvOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 8),
    _CaviIntEgrRcvOAMCells_Type()
)
caviIntEgrRcvOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrRcvOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrRcvOAMCells.setDescription("The number of OAM cells received from the switch at the traffic management and policing device during a 15 minute interval.")
_CaviIntEgrRMCells_Type = Counter32
_CaviIntEgrRMCells_Object = MibTableColumn
caviIntEgrRMCells = _CaviIntEgrRMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 9),
    _CaviIntEgrRMCells_Type()
)
caviIntEgrRMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrRMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrRMCells.setDescription("The number of RM cells transmitted to the network from the switch during a 15 minute interval.")
_CaviIntEgrXmtEFCICells_Type = Counter32
_CaviIntEgrXmtEFCICells_Object = MibTableColumn
caviIntEgrXmtEFCICells = _CaviIntEgrXmtEFCICells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 10),
    _CaviIntEgrXmtEFCICells_Type()
)
caviIntEgrXmtEFCICells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrXmtEFCICells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrXmtEFCICells.setDescription("The number of EFCI cells transmitted to the network after traffic management and policing during a 15 minute interval.")
_CaviIntEgrRcvEFCICells_Type = Counter32
_CaviIntEgrRcvEFCICells_Object = MibTableColumn
caviIntEgrRcvEFCICells = _CaviIntEgrRcvEFCICells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 11),
    _CaviIntEgrRcvEFCICells_Type()
)
caviIntEgrRcvEFCICells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrRcvEFCICells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrRcvEFCICells.setDescription("The number of EFCI cells received from the switch at traffic management and policing device during a 15 minute interval.")
_CaviIntEgrXmtOAMCells_Type = Counter32
_CaviIntEgrXmtOAMCells_Object = MibTableColumn
caviIntEgrXmtOAMCells = _CaviIntEgrXmtOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 12),
    _CaviIntEgrXmtOAMCells_Type()
)
caviIntEgrXmtOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntEgrXmtOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntEgrXmtOAMCells.setDescription("The number of OAM loopback cells transmitted to network after traffic management and policing during a 15 minute interval.")
_CaviHighIntEgrRcvClp0Cells_Type = Counter32
_CaviHighIntEgrRcvClp0Cells_Object = MibTableColumn
caviHighIntEgrRcvClp0Cells = _CaviHighIntEgrRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 13),
    _CaviHighIntEgrRcvClp0Cells_Type()
)
caviHighIntEgrRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntEgrRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntEgrRcvClp0Cells.setDescription("The upper 32 bits of the number of CLP-0 cells received from switch at the traffic management and policing device during a 15 minute interval.")
_CaviHighIntEgrRcvClp1Cells_Type = Counter32
_CaviHighIntEgrRcvClp1Cells_Object = MibTableColumn
caviHighIntEgrRcvClp1Cells = _CaviHighIntEgrRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 14),
    _CaviHighIntEgrRcvClp1Cells_Type()
)
caviHighIntEgrRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntEgrRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntEgrRcvClp1Cells.setDescription("The upper 32 bits of the number of CLP-1 cells received from switch at the traffic management and policing device during a 15 minute interval.")
_CaviHighIntEgrClp0DiscCells_Type = Counter32
_CaviHighIntEgrClp0DiscCells_Object = MibTableColumn
caviHighIntEgrClp0DiscCells = _CaviHighIntEgrClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 15),
    _CaviHighIntEgrClp0DiscCells_Type()
)
caviHighIntEgrClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntEgrClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntEgrClp0DiscCells.setDescription("The upper 32 bits of the number of CLP-0 cells discarded due to policing during a 15 minute interval.")
_CaviHighIntEgrClp1DiscCells_Type = Counter32
_CaviHighIntEgrClp1DiscCells_Object = MibTableColumn
caviHighIntEgrClp1DiscCells = _CaviHighIntEgrClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 16),
    _CaviHighIntEgrClp1DiscCells_Type()
)
caviHighIntEgrClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntEgrClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntEgrClp1DiscCells.setDescription("The upper 32 bits of the number of CLP-1 cells discarded due to policing during a 15 minute interval.")
_CaviHighIntEgrXmtClp0Cells_Type = Counter32
_CaviHighIntEgrXmtClp0Cells_Object = MibTableColumn
caviHighIntEgrXmtClp0Cells = _CaviHighIntEgrXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 17),
    _CaviHighIntEgrXmtClp0Cells_Type()
)
caviHighIntEgrXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntEgrXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntEgrXmtClp0Cells.setDescription("The upper 32 bits of the number of CLP-0 cells transmitted to the network after traffic management and policing during a 15 minute interval.")
_CaviHighIntEgrXmtClp1Cells_Type = Counter32
_CaviHighIntEgrXmtClp1Cells_Object = MibTableColumn
caviHighIntEgrXmtClp1Cells = _CaviHighIntEgrXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 18),
    _CaviHighIntEgrXmtClp1Cells_Type()
)
caviHighIntEgrXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntEgrXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntEgrXmtClp1Cells.setDescription("The upper 32 bits of the number of CLP-1 cells transmitted to the network after traffic management and policing during a 15 minute interval.")
_CaviHIntEgrRcvClp0Cells_Type = Counter64
_CaviHIntEgrRcvClp0Cells_Object = MibTableColumn
caviHIntEgrRcvClp0Cells = _CaviHIntEgrRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 19),
    _CaviHIntEgrRcvClp0Cells_Type()
)
caviHIntEgrRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntEgrRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntEgrRcvClp0Cells.setDescription("The 64 bit version of the number of CLP-0 cells received from switch at the traffic management and policing device during a 15 minute interval.")
_CaviHIntEgrRcvClp1Cells_Type = Counter64
_CaviHIntEgrRcvClp1Cells_Object = MibTableColumn
caviHIntEgrRcvClp1Cells = _CaviHIntEgrRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 20),
    _CaviHIntEgrRcvClp1Cells_Type()
)
caviHIntEgrRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntEgrRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntEgrRcvClp1Cells.setDescription("The 64 bit version of the number of CLP-1 cells received from switch at the traffic management and policing device during a 15 minute interval.")
_CaviHIntEgrClp0DiscCells_Type = Counter64
_CaviHIntEgrClp0DiscCells_Object = MibTableColumn
caviHIntEgrClp0DiscCells = _CaviHIntEgrClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 21),
    _CaviHIntEgrClp0DiscCells_Type()
)
caviHIntEgrClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntEgrClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntEgrClp0DiscCells.setDescription("The 64 bit version of the number of CLP-0 cells discarded due to policing during a 15 minute interval.")
_CaviHIntEgrClp1DiscCells_Type = Counter64
_CaviHIntEgrClp1DiscCells_Object = MibTableColumn
caviHIntEgrClp1DiscCells = _CaviHIntEgrClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 22),
    _CaviHIntEgrClp1DiscCells_Type()
)
caviHIntEgrClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntEgrClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntEgrClp1DiscCells.setDescription("The 64 bit version of the number of CLP-1 cells discarded due to policing during a 15 minute interval.")
_CaviHIntEgrXmtClp0Cells_Type = Counter64
_CaviHIntEgrXmtClp0Cells_Object = MibTableColumn
caviHIntEgrXmtClp0Cells = _CaviHIntEgrXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 23),
    _CaviHIntEgrXmtClp0Cells_Type()
)
caviHIntEgrXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntEgrXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntEgrXmtClp0Cells.setDescription("The 64 bit version of the number of CLP-0 cells transmitted to the network after traffic management and policing during a 15 minute interval.")
_CaviHIntEgrXmtClp1Cells_Type = Counter64
_CaviHIntEgrXmtClp1Cells_Object = MibTableColumn
caviHIntEgrXmtClp1Cells = _CaviHIntEgrXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 2, 1, 24),
    _CaviHIntEgrXmtClp1Cells_Type()
)
caviHIntEgrXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntEgrXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntEgrXmtClp1Cells.setDescription("The 64 bit version of the number of CLP-1 cells transmitted to the network after traffic management and policing during a 15 minute interval.")
_CaviStatIngressTable_Object = MibTable
caviStatIngressTable = _CaviStatIngressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3)
)
if mibBuilder.loadTexts:
    caviStatIngressTable.setStatus("current")
if mibBuilder.loadTexts:
    caviStatIngressTable.setDescription("This table reflects real time statistics associated with each of the ATM virtual interfaces on the ingress side.")
_CaviStatIngressEntry_Object = MibTableRow
caviStatIngressEntry = _CaviStatIngressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1)
)
caviStatIngressEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    caviStatIngressEntry.setStatus("current")
if mibBuilder.loadTexts:
    caviStatIngressEntry.setDescription("An entry for egress ATM virtual interface statistics. In all the following descriptions, CLP-0 means Cell Loss Priority = 0, CLP-1 means Cell Loss Priority = 1. Statistics are being collected before and after the traffic management and policing device.")
_CaviIngRcvClp0Cells_Type = Counter32
_CaviIngRcvClp0Cells_Object = MibTableColumn
caviIngRcvClp0Cells = _CaviIngRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 1),
    _CaviIngRcvClp0Cells_Type()
)
caviIngRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngRcvClp0Cells.setDescription("The number of CLP-0 cells received from network at the traffic management and policing device in ingress direction.")
_CaviIngRcvClp1Cells_Type = Counter32
_CaviIngRcvClp1Cells_Object = MibTableColumn
caviIngRcvClp1Cells = _CaviIngRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 2),
    _CaviIngRcvClp1Cells_Type()
)
caviIngRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngRcvClp1Cells.setDescription("The number of CLP-1 cells received from network at the traffic management and policing device in ingress direction.")
_CaviIngClp0DiscCells_Type = Counter32
_CaviIngClp0DiscCells_Object = MibTableColumn
caviIngClp0DiscCells = _CaviIngClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 3),
    _CaviIngClp0DiscCells_Type()
)
caviIngClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngClp0DiscCells.setDescription("The number of CLP-0 cells discarded due to policing in ingress direction.")
_CaviIngClp1DiscCells_Type = Counter32
_CaviIngClp1DiscCells_Object = MibTableColumn
caviIngClp1DiscCells = _CaviIngClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 4),
    _CaviIngClp1DiscCells_Type()
)
caviIngClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngClp1DiscCells.setDescription("The number of CLP-1 cells discarded due to policing in ingress direction.")
_CaviIngXmtClp0Cells_Type = Counter32
_CaviIngXmtClp0Cells_Object = MibTableColumn
caviIngXmtClp0Cells = _CaviIngXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 5),
    _CaviIngXmtClp0Cells_Type()
)
caviIngXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngXmtClp0Cells.setDescription("The number of CLP-0 cells transmitted to the switch after traffic management and policing in ingress direction.")
_CaviIngXmtClp1Cells_Type = Counter32
_CaviIngXmtClp1Cells_Object = MibTableColumn
caviIngXmtClp1Cells = _CaviIngXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 6),
    _CaviIngXmtClp1Cells_Type()
)
caviIngXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngXmtClp1Cells.setDescription("The number of CLP-1 cells transmitted to the switch after traffic management and policing in ingress direction.")
_CaviIngRcvOAMCells_Type = Counter32
_CaviIngRcvOAMCells_Object = MibTableColumn
caviIngRcvOAMCells = _CaviIngRcvOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 7),
    _CaviIngRcvOAMCells_Type()
)
caviIngRcvOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngRcvOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngRcvOAMCells.setDescription("The number of OAM cells received from the network at the traffic management and policing device in ingress direction.")
_CaviIngRMCells_Type = Counter32
_CaviIngRMCells_Object = MibTableColumn
caviIngRMCells = _CaviIngRMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 8),
    _CaviIngRMCells_Type()
)
caviIngRMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngRMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngRMCells.setDescription("The number of RM cells transmitted to the switch from the network in ingress direction.")
_CaviIngXmtEFCICells_Type = Counter32
_CaviIngXmtEFCICells_Object = MibTableColumn
caviIngXmtEFCICells = _CaviIngXmtEFCICells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 9),
    _CaviIngXmtEFCICells_Type()
)
caviIngXmtEFCICells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngXmtEFCICells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngXmtEFCICells.setDescription("The number of EFCI cells transmitted to the switch after traffic management and policing in ingress direction.")
_CaviIngRcvEFCICells_Type = Counter32
_CaviIngRcvEFCICells_Object = MibTableColumn
caviIngRcvEFCICells = _CaviIngRcvEFCICells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 10),
    _CaviIngRcvEFCICells_Type()
)
caviIngRcvEFCICells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngRcvEFCICells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngRcvEFCICells.setDescription("The number of EFCI cells received from the network at traffic management and policing device in ingress direction.")
_CaviIngXmtOAMCells_Type = Counter32
_CaviIngXmtOAMCells_Object = MibTableColumn
caviIngXmtOAMCells = _CaviIngXmtOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 11),
    _CaviIngXmtOAMCells_Type()
)
caviIngXmtOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIngXmtOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIngXmtOAMCells.setDescription("The number of OAM loopback cells transmitted to switch after traffic management and policing in ingress direction.")
_CaviHIngRcvClp0Cells_Type = Counter64
_CaviHIngRcvClp0Cells_Object = MibTableColumn
caviHIngRcvClp0Cells = _CaviHIngRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 12),
    _CaviHIngRcvClp0Cells_Type()
)
caviHIngRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIngRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIngRcvClp0Cells.setDescription("The 64-bit version of caviIngRcvClp0Cells in ingress direction.")
_CaviHIngRcvClp1Cells_Type = Counter64
_CaviHIngRcvClp1Cells_Object = MibTableColumn
caviHIngRcvClp1Cells = _CaviHIngRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 13),
    _CaviHIngRcvClp1Cells_Type()
)
caviHIngRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIngRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIngRcvClp1Cells.setDescription("The 64-bit version of caviIngRcvClp1Cells in ingress direction.")
_CaviHighIngRcvClp0Cells_Type = Counter32
_CaviHighIngRcvClp0Cells_Object = MibTableColumn
caviHighIngRcvClp0Cells = _CaviHighIngRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 14),
    _CaviHighIngRcvClp0Cells_Type()
)
caviHighIngRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIngRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIngRcvClp0Cells.setDescription("The upper 32 bits of the number of CLP-0 cells received from network at the traffic management and policing device in ingress direction.")
_CaviHighIngRcvClp1Cells_Type = Counter32
_CaviHighIngRcvClp1Cells_Object = MibTableColumn
caviHighIngRcvClp1Cells = _CaviHighIngRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 15),
    _CaviHighIngRcvClp1Cells_Type()
)
caviHighIngRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIngRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIngRcvClp1Cells.setDescription("The upper 32 bits of the number of CLP-1 cells received from network at the traffic management and policing device in ingress direction.")
_CaviHighIngClp0DiscCells_Type = Counter32
_CaviHighIngClp0DiscCells_Object = MibTableColumn
caviHighIngClp0DiscCells = _CaviHighIngClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 16),
    _CaviHighIngClp0DiscCells_Type()
)
caviHighIngClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIngClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIngClp0DiscCells.setDescription("The upper 32 bits of the number of CLP-0 cells discarded due to policing in ingress direction.")
_CaviHighIngClp1DiscCells_Type = Counter32
_CaviHighIngClp1DiscCells_Object = MibTableColumn
caviHighIngClp1DiscCells = _CaviHighIngClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 17),
    _CaviHighIngClp1DiscCells_Type()
)
caviHighIngClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIngClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIngClp1DiscCells.setDescription("The upper 32 bits of the number of CLP-1 cells discarded due to policing in ingress direction.")
_CaviHighIngXmtClp0Cells_Type = Counter32
_CaviHighIngXmtClp0Cells_Object = MibTableColumn
caviHighIngXmtClp0Cells = _CaviHighIngXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 18),
    _CaviHighIngXmtClp0Cells_Type()
)
caviHighIngXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIngXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIngXmtClp0Cells.setDescription("The upper 32 bits of the number of CLP-0 cells transmitted to the switch after traffic management and policing in ingress direction.")
_CaviHighIngXmtClp1Cells_Type = Counter32
_CaviHighIngXmtClp1Cells_Object = MibTableColumn
caviHighIngXmtClp1Cells = _CaviHighIngXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 19),
    _CaviHighIngXmtClp1Cells_Type()
)
caviHighIngXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIngXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIngXmtClp1Cells.setDescription("The upper 32 bits of the number of CLP-1 cells transmitted to the switch after traffic management and policing in ingress direction.")
_CaviHIngClp0DiscCells_Type = Counter64
_CaviHIngClp0DiscCells_Object = MibTableColumn
caviHIngClp0DiscCells = _CaviHIngClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 20),
    _CaviHIngClp0DiscCells_Type()
)
caviHIngClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIngClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIngClp0DiscCells.setDescription("The 64 bit version of the number of CLP-0 cells discarded due to policing in ingress direction.")
_CaviHIngClp1DiscCells_Type = Counter64
_CaviHIngClp1DiscCells_Object = MibTableColumn
caviHIngClp1DiscCells = _CaviHIngClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 21),
    _CaviHIngClp1DiscCells_Type()
)
caviHIngClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIngClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIngClp1DiscCells.setDescription("The 64 bit version of the number of CLP-1 cells discarded due to policing in ingress direction.")
_CaviHIngXmtClp0Cells_Type = Counter64
_CaviHIngXmtClp0Cells_Object = MibTableColumn
caviHIngXmtClp0Cells = _CaviHIngXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 22),
    _CaviHIngXmtClp0Cells_Type()
)
caviHIngXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIngXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIngXmtClp0Cells.setDescription("The 64 bit version of the number of CLP-0 cells transmitted to the switch after traffic management and policing in ingress direction.")
_CaviHIngXmtClp1Cells_Type = Counter64
_CaviHIngXmtClp1Cells_Object = MibTableColumn
caviHIngXmtClp1Cells = _CaviHIngXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 3, 1, 23),
    _CaviHIngXmtClp1Cells_Type()
)
caviHIngXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIngXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIngXmtClp1Cells.setDescription("The 64 bit version of the number of CLP-1 cells transmitted to the switch after traffic management and policing in ingress direction.")
_CaviIngressIntervalTable_Object = MibTable
caviIngressIntervalTable = _CaviIngressIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4)
)
if mibBuilder.loadTexts:
    caviIngressIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    caviIngressIntervalTable.setDescription("This table reflects interval statistics associated with each of the ATM virtual interfaces on the ingress side.")
_CaviIngressIntervalEntry_Object = MibTableRow
caviIngressIntervalEntry = _CaviIngressIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1)
)
caviIngressIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-VIRTUAL-IF-MIB", "caviIngressIntervalNumber"),
)
if mibBuilder.loadTexts:
    caviIngressIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    caviIngressIntervalEntry.setDescription("An entry for ingress ATM virtual interface interval statistics. In addition to the current 15-minute interval bucket, the previous 24 hours worth of 15-minute interval buckets are collected for each ATM virtual interface. Statistics are being collected before and after the traffic management and policing device, in ingress direction.")


class _CaviIngressIntervalNumber_Type(Unsigned32):
    """Custom type caviIngressIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CaviIngressIntervalNumber_Type.__name__ = "Unsigned32"
_CaviIngressIntervalNumber_Object = MibTableColumn
caviIngressIntervalNumber = _CaviIngressIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 1),
    _CaviIngressIntervalNumber_Type()
)
caviIngressIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caviIngressIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    caviIngressIntervalNumber.setDescription("A number used to uniquely identify a ATM virtual interface's interval statistics. 0 is used to identify the current 15-minute interval, which is currently being updated. 1-96 identify the previous 24 hours of 15-minute interval buckets, where interval 1 representing the most recent 15-minute interval and interval 96 representing the least recent 15-minute interval")
_CaviIntIngRcvClp0Cells_Type = Counter32
_CaviIntIngRcvClp0Cells_Object = MibTableColumn
caviIntIngRcvClp0Cells = _CaviIntIngRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 2),
    _CaviIntIngRcvClp0Cells_Type()
)
caviIntIngRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngRcvClp0Cells.setDescription("The number of CLP-0 cells received from network at the traffic management and policing device in ingress direction, during a 15-minute interval.")
_CaviIntIngRcvClp1Cells_Type = Counter32
_CaviIntIngRcvClp1Cells_Object = MibTableColumn
caviIntIngRcvClp1Cells = _CaviIntIngRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 3),
    _CaviIntIngRcvClp1Cells_Type()
)
caviIntIngRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngRcvClp1Cells.setDescription("The number of CLP-1 cells received from network at the traffic management and policing device in ingress direction, during a 15-minute interval.")
_CaviIntIngClp0DiscCells_Type = Counter32
_CaviIntIngClp0DiscCells_Object = MibTableColumn
caviIntIngClp0DiscCells = _CaviIntIngClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 4),
    _CaviIntIngClp0DiscCells_Type()
)
caviIntIngClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngClp0DiscCells.setDescription("The number of CLP-0 cells discarded due to policing in ingress direction, during a 15-minute interval.")
_CaviIntIngClp1DiscCells_Type = Counter32
_CaviIntIngClp1DiscCells_Object = MibTableColumn
caviIntIngClp1DiscCells = _CaviIntIngClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 5),
    _CaviIntIngClp1DiscCells_Type()
)
caviIntIngClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngClp1DiscCells.setDescription("The number of CLP-1 cells discarded due to policing in ingress direction, during a 15-minute interval .")
_CaviIntIngXmtClp0Cells_Type = Counter32
_CaviIntIngXmtClp0Cells_Object = MibTableColumn
caviIntIngXmtClp0Cells = _CaviIntIngXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 6),
    _CaviIntIngXmtClp0Cells_Type()
)
caviIntIngXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngXmtClp0Cells.setDescription("The number of CLP-0 cells transmitted to the switch after traffic management and policing in ingress direction, during a 15-minute interval.")
_CaviIntIngXmtClp1Cells_Type = Counter32
_CaviIntIngXmtClp1Cells_Object = MibTableColumn
caviIntIngXmtClp1Cells = _CaviIntIngXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 7),
    _CaviIntIngXmtClp1Cells_Type()
)
caviIntIngXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngXmtClp1Cells.setDescription("The number of CLP-1 cells transmitted to the switch after traffic management and policing in ingress direction, during a 15-minute interval.")
_CaviIntIngRcvOAMCells_Type = Counter32
_CaviIntIngRcvOAMCells_Object = MibTableColumn
caviIntIngRcvOAMCells = _CaviIntIngRcvOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 8),
    _CaviIntIngRcvOAMCells_Type()
)
caviIntIngRcvOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngRcvOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngRcvOAMCells.setDescription("The number of OAM cells received from the network at the traffic management and policing device in ingress direction, during a 15-minute interval.")
_CaviIntIngRMCells_Type = Counter32
_CaviIntIngRMCells_Object = MibTableColumn
caviIntIngRMCells = _CaviIntIngRMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 9),
    _CaviIntIngRMCells_Type()
)
caviIntIngRMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngRMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngRMCells.setDescription("The number of RM cells transmitted to the switch from the network in ingress direction, during a 15-minute interval.")
_CaviIntIngXmtEFCICells_Type = Counter32
_CaviIntIngXmtEFCICells_Object = MibTableColumn
caviIntIngXmtEFCICells = _CaviIntIngXmtEFCICells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 10),
    _CaviIntIngXmtEFCICells_Type()
)
caviIntIngXmtEFCICells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngXmtEFCICells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngXmtEFCICells.setDescription("The number of EFCI cells transmitted to the switch after traffic management and policing in ingress direction, during a 15-minute interval.")
_CaviIntIngRcvEFCICells_Type = Counter32
_CaviIntIngRcvEFCICells_Object = MibTableColumn
caviIntIngRcvEFCICells = _CaviIntIngRcvEFCICells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 11),
    _CaviIntIngRcvEFCICells_Type()
)
caviIntIngRcvEFCICells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngRcvEFCICells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngRcvEFCICells.setDescription("The number of EFCI cells received from the network at traffic management and policing device in ingress direction, during a 15-minute interval.")
_CaviIntIngXmtOAMCells_Type = Counter32
_CaviIntIngXmtOAMCells_Object = MibTableColumn
caviIntIngXmtOAMCells = _CaviIntIngXmtOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 12),
    _CaviIntIngXmtOAMCells_Type()
)
caviIntIngXmtOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviIntIngXmtOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caviIntIngXmtOAMCells.setDescription("The number of OAM loopback cells transmitted to switch after traffic management and policing in ingress direction, during a 15-minute interval.")
_CaviHighIntIngRcvClp0Cells_Type = Counter32
_CaviHighIntIngRcvClp0Cells_Object = MibTableColumn
caviHighIntIngRcvClp0Cells = _CaviHighIntIngRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 13),
    _CaviHighIntIngRcvClp0Cells_Type()
)
caviHighIntIngRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntIngRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntIngRcvClp0Cells.setDescription("The upper 32 bits of the number of CLP-0 cells received from network at the traffic management and policing device in ingress direction, during a 15-minute interval.")
_CaviHighIntIngRcvClp1Cells_Type = Counter32
_CaviHighIntIngRcvClp1Cells_Object = MibTableColumn
caviHighIntIngRcvClp1Cells = _CaviHighIntIngRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 14),
    _CaviHighIntIngRcvClp1Cells_Type()
)
caviHighIntIngRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntIngRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntIngRcvClp1Cells.setDescription("The upper 32 bits of the number of CLP-1 cells received from network at the traffic management and policing device in ingress direction, during a 15-minute interval.")
_CaviHighIntIngClp0DiscCells_Type = Counter32
_CaviHighIntIngClp0DiscCells_Object = MibTableColumn
caviHighIntIngClp0DiscCells = _CaviHighIntIngClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 15),
    _CaviHighIntIngClp0DiscCells_Type()
)
caviHighIntIngClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntIngClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntIngClp0DiscCells.setDescription("The upper 32 bits of the number of CLP-0 cells discarded due to policing in ingress direction, during a 15-minute interval.")
_CaviHighIntIngClp1DiscCells_Type = Counter32
_CaviHighIntIngClp1DiscCells_Object = MibTableColumn
caviHighIntIngClp1DiscCells = _CaviHighIntIngClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 16),
    _CaviHighIntIngClp1DiscCells_Type()
)
caviHighIntIngClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntIngClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntIngClp1DiscCells.setDescription("The upper 32 bits of the number of CLP-1 cells discarded due to policing in ingress direction, during a 15-minute interval.")
_CaviHighIntIngXmtClp0Cells_Type = Counter32
_CaviHighIntIngXmtClp0Cells_Object = MibTableColumn
caviHighIntIngXmtClp0Cells = _CaviHighIntIngXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 17),
    _CaviHighIntIngXmtClp0Cells_Type()
)
caviHighIntIngXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntIngXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntIngXmtClp0Cells.setDescription("The upper 32 bits of the number of CLP-0 cells transmitted to the switch after traffic management and policing in ingress direction, during a 15-minute interval.")
_CaviHighIntIngXmtClp1Cells_Type = Counter32
_CaviHighIntIngXmtClp1Cells_Object = MibTableColumn
caviHighIntIngXmtClp1Cells = _CaviHighIntIngXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 18),
    _CaviHighIntIngXmtClp1Cells_Type()
)
caviHighIntIngXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHighIntIngXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHighIntIngXmtClp1Cells.setDescription("The upper 32 bits of the number of CLP-1 cells transmitted to the switch after traffic management and policing in ingress direction, during a 15-minute interval.")
_CaviHIntIngRcvClp0Cells_Type = Counter64
_CaviHIntIngRcvClp0Cells_Object = MibTableColumn
caviHIntIngRcvClp0Cells = _CaviHIntIngRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 19),
    _CaviHIntIngRcvClp0Cells_Type()
)
caviHIntIngRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntIngRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntIngRcvClp0Cells.setDescription("The 64-bit version of the number of CLP-0 cells received from network at the traffic management and policing device in ingress direction, during a 15-minute interval.")
_CaviHIntIngRcvClp1Cells_Type = Counter64
_CaviHIntIngRcvClp1Cells_Object = MibTableColumn
caviHIntIngRcvClp1Cells = _CaviHIntIngRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 20),
    _CaviHIntIngRcvClp1Cells_Type()
)
caviHIntIngRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntIngRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntIngRcvClp1Cells.setDescription("The 64-bit version of the number of CLP-1 cells received from network at the traffic management and policing device in ingress direction, during a 15-minute interval.")
_CaviHIntIngClp0DiscCells_Type = Counter64
_CaviHIntIngClp0DiscCells_Object = MibTableColumn
caviHIntIngClp0DiscCells = _CaviHIntIngClp0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 21),
    _CaviHIntIngClp0DiscCells_Type()
)
caviHIntIngClp0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntIngClp0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntIngClp0DiscCells.setDescription("The 64 bit version of the number of CLP-0 cells discarded due to policing in ingress direction, during a 15-minute interval.")
_CaviHIntIngClp1DiscCells_Type = Counter64
_CaviHIntIngClp1DiscCells_Object = MibTableColumn
caviHIntIngClp1DiscCells = _CaviHIntIngClp1DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 22),
    _CaviHIntIngClp1DiscCells_Type()
)
caviHIntIngClp1DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntIngClp1DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntIngClp1DiscCells.setDescription("The 64 bit version of the number of CLP-1 cells discarded due to policing in ingress direction, during a 15-minute interval.")
_CaviHIntIngXmtClp0Cells_Type = Counter64
_CaviHIntIngXmtClp0Cells_Object = MibTableColumn
caviHIntIngXmtClp0Cells = _CaviHIntIngXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 23),
    _CaviHIntIngXmtClp0Cells_Type()
)
caviHIntIngXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntIngXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntIngXmtClp0Cells.setDescription("The 64 bit version of the number of CLP-0 cells transmitted to the switch after traffic management and policing in ingress direction, during a 15-minute interval.")
_CaviHIntIngXmtClp1Cells_Type = Counter64
_CaviHIntIngXmtClp1Cells_Object = MibTableColumn
caviHIntIngXmtClp1Cells = _CaviHIntIngXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 1, 2, 4, 1, 24),
    _CaviHIntIngXmtClp1Cells_Type()
)
caviHIntIngXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caviHIntIngXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caviHIntIngXmtClp1Cells.setDescription("The 64 bit version of the number of CLP-1 cells transmitted to the switch after traffic management and policing in ingress direction, during a 15-minute interval.")
_CaviMIBConformance_ObjectIdentity = ObjectIdentity
caviMIBConformance = _CaviMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3)
)
_CaviMIBCompliances_ObjectIdentity = ObjectIdentity
caviMIBCompliances = _CaviMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 1)
)
_CaviMIBGroups_ObjectIdentity = ObjectIdentity
caviMIBGroups = _CaviMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2)
)

# Managed Objects groups

caviMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 1)
)
caviMIBGroup.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviPhyIfIndex"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviViIfIndex"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviMinRate"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviMaxRate"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviFileId"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIfType"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviVpiNum"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviRowStatus"))
)
if mibBuilder.loadTexts:
    caviMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caviMIBGroup.setDescription("These are objects related to ciscoAtmVirtualIf configuration group.")

caviEgressStatMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 2)
)
caviEgressStatMIBGroup.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRcvOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrXmtEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRcvEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrXmtOAMCells"))
)
if mibBuilder.loadTexts:
    caviEgressStatMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caviEgressStatMIBGroup.setDescription("These are objects related to the ATM virtual interface statistics group caviStatistics.")

caviEgressHighSpeedStatMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 3)
)
caviEgressHighSpeedStatMIBGroup.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviHEgrXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHEgrXmtClp1Cells"))
)
if mibBuilder.loadTexts:
    caviEgressHighSpeedStatMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caviEgressHighSpeedStatMIBGroup.setDescription("These statistics apply to ingress ATM virtual interfaces with speed of OC12 or higher.")

caviEgressIntervalMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 4)
)
caviEgressIntervalMIBGroup.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressIntervalNumber"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRcvOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrXmtEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRcvEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrXmtOAMCells"))
)
if mibBuilder.loadTexts:
    caviEgressIntervalMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caviEgressIntervalMIBGroup.setDescription("These are objects related to the ATM virtual interface interval statistics group.")

caviIngressStatMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 5)
)
caviIngressStatMIBGroup.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRcvOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngXmtEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRcvEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngXmtOAMCells"))
)
if mibBuilder.loadTexts:
    caviIngressStatMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caviIngressStatMIBGroup.setDescription("These are objects related to the ingress ATM virtual interface statistics.")

caviIngressHighSpeedStatMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 6)
)
caviIngressHighSpeedStatMIBGroup.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngRcvClp1Cells"))
)
if mibBuilder.loadTexts:
    caviIngressHighSpeedStatMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caviIngressHighSpeedStatMIBGroup.setDescription("These statistics apply to ingress ATM virtual interfaces with speed of OC12 or higher.")

caviMIBGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 7)
)
caviMIBGroupRev1.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviPhyIfIndex"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviViIfIndex"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviMinRate"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviMaxRate"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviFileId"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIfType"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviVpiNum"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviRowStatus"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviMinVpiNum"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviMaxVpiNum"))
)
if mibBuilder.loadTexts:
    caviMIBGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    caviMIBGroupRev1.setDescription("Definition of additional objects caviMinVpiNum and caviMaxVpiNum, which are required to support the evuni and evnni functionality.")

caviEgressStatMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 8)
)
caviEgressStatMIBGroup1.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRcvOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrXmtEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrRcvEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgrXmtOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighEgrRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighEgrRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighEgrClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighEgrClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighEgrXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighEgrXmtClp1Cells"))
)
if mibBuilder.loadTexts:
    caviEgressStatMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    caviEgressStatMIBGroup1.setDescription("These are objects related to the ATM virtual interface statistics group caviStatistics.")

caviEgressHighSpeedStatMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 9)
)
caviEgressHighSpeedStatMIBGroup1.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviHEgrXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHEgrXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHEgrRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHEgrRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHEgrClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHEgrClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntEgrRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntEgrRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntEgrClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntEgrClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntEgrXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntEgrXmtClp1Cells"))
)
if mibBuilder.loadTexts:
    caviEgressHighSpeedStatMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    caviEgressHighSpeedStatMIBGroup1.setDescription("These statistics apply to ingress ATM virtual interfaces with speed of OC12 or higher.")

caviEgressIntervalMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 10)
)
caviEgressIntervalMIBGroup1.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressIntervalNumber"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRcvOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrXmtEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrRcvEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntEgrXmtOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntEgrRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntEgrRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntEgrClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntEgrClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntEgrXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntEgrXmtClp1Cells"))
)
if mibBuilder.loadTexts:
    caviEgressIntervalMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    caviEgressIntervalMIBGroup1.setDescription("These are objects related to the ATM virtual interface interval statistics group.")

caviIngressStatMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 11)
)
caviIngressStatMIBGroup1.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRcvOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngXmtEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngRcvEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngXmtOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIngRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIngRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIngClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIngClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIngXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIngXmtClp1Cells"))
)
if mibBuilder.loadTexts:
    caviIngressStatMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    caviIngressStatMIBGroup1.setDescription("These are objects related to the ingress ATM virtual interface statistics.")

caviIngHighSpeedStatMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 12)
)
caviIngHighSpeedStatMIBGroup1.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngXmtClp1Cells"))
)
if mibBuilder.loadTexts:
    caviIngHighSpeedStatMIBGroup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    caviIngHighSpeedStatMIBGroup1.setDescription("These statistics apply to ingress ATM virtual interfaces with speed of OC12 or higher.")

caviIngressIntervalStatMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 13)
)
caviIngressIntervalStatMIBGroup.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngRcvOAMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngRMCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngXmtEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngRcvEFCICells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIntIngXmtOAMCells"))
)
if mibBuilder.loadTexts:
    caviIngressIntervalStatMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    caviIngressIntervalStatMIBGroup.setDescription("These are objects related to the ingress ATM virtual interface statistics.")

caviIngHighSpeedStatMIBGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 2, 14)
)
caviIngHighSpeedStatMIBGroup2.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntIngRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntIngRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntIngClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntIngClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntIngXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHighIntIngXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIngXmtClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntIngRcvClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntIngRcvClp1Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntIngClp0DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntIngClp1DiscCells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntIngXmtClp0Cells"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviHIntIngXmtClp1Cells"))
)
if mibBuilder.loadTexts:
    caviIngHighSpeedStatMIBGroup2.setStatus("current")
if mibBuilder.loadTexts:
    caviIngHighSpeedStatMIBGroup2.setDescription("These statistics apply to ingress ATM virtual interfaces with speed of OC12 or higher.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

caviMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 1, 1)
)
caviMIBCompliance.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviMIBGroup"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressStatMIBGroup"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressHighSpeedStatMIBGroup"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressIntervalMIBGroup"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngressStatMIBGroup"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngressHighSpeedStatMIBGroup"))
)
if mibBuilder.loadTexts:
    caviMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    caviMIBCompliance.setDescription("The Compliance statement for cisco AtmVirtualIf management group.")

caviMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 1, 2)
)
caviMIBComplianceRev1.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviMIBGroupRev1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressStatMIBGroup"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressHighSpeedStatMIBGroup"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressIntervalMIBGroup"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngressStatMIBGroup"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngressHighSpeedStatMIBGroup"))
)
if mibBuilder.loadTexts:
    caviMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    caviMIBComplianceRev1.setDescription("Compliance statement for cisco AtmVirtualIf management group with support for virtual user and network ports")

caviMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 1, 3)
)
caviMIBComplianceRev2.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviMIBGroupRev1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressStatMIBGroup1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressHighSpeedStatMIBGroup1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressIntervalMIBGroup1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngressStatMIBGroup1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngHighSpeedStatMIBGroup1"))
)
if mibBuilder.loadTexts:
    caviMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    caviMIBComplianceRev2.setDescription("Compliance statement for cisco AtmVirtualIf management group with support for virtual user and network ports")

caviMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 129, 3, 1, 4)
)
caviMIBComplianceRev3.setObjects(
      *(("CISCO-ATM-VIRTUAL-IF-MIB", "caviMIBGroupRev1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressStatMIBGroup1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressHighSpeedStatMIBGroup1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviEgressIntervalMIBGroup1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngressStatMIBGroup1"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngHighSpeedStatMIBGroup2"),
        ("CISCO-ATM-VIRTUAL-IF-MIB", "caviIngressIntervalStatMIBGroup"))
)
if mibBuilder.loadTexts:
    caviMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caviMIBComplianceRev3.setDescription("Compliance statement for cisco AtmVirtualIf management group with support for virtual user and network ports")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-VIRTUAL-IF-MIB",
    **{"ciscoAtmVirtualIfMIB": ciscoAtmVirtualIfMIB,
       "ciscoAtmVirtualIfMIBObjects": ciscoAtmVirtualIfMIBObjects,
       "caviConfig": caviConfig,
       "caviTable": caviTable,
       "caviEntry": caviEntry,
       "caviIndex": caviIndex,
       "caviPhyIfIndex": caviPhyIfIndex,
       "caviViIfIndex": caviViIfIndex,
       "caviMinRate": caviMinRate,
       "caviMaxRate": caviMaxRate,
       "caviFileId": caviFileId,
       "caviIfType": caviIfType,
       "caviVpiNum": caviVpiNum,
       "caviRowStatus": caviRowStatus,
       "caviMinVpiNum": caviMinVpiNum,
       "caviMaxVpiNum": caviMaxVpiNum,
       "caviStatistics": caviStatistics,
       "caviStatEgressTable": caviStatEgressTable,
       "caviStatEgressEntry": caviStatEgressEntry,
       "caviEgrRcvClp0Cells": caviEgrRcvClp0Cells,
       "caviEgrRcvClp1Cells": caviEgrRcvClp1Cells,
       "caviEgrClp0DiscCells": caviEgrClp0DiscCells,
       "caviEgrClp1DiscCells": caviEgrClp1DiscCells,
       "caviEgrXmtClp0Cells": caviEgrXmtClp0Cells,
       "caviEgrXmtClp1Cells": caviEgrXmtClp1Cells,
       "caviEgrRcvOAMCells": caviEgrRcvOAMCells,
       "caviEgrRMCells": caviEgrRMCells,
       "caviEgrXmtEFCICells": caviEgrXmtEFCICells,
       "caviEgrRcvEFCICells": caviEgrRcvEFCICells,
       "caviEgrXmtOAMCells": caviEgrXmtOAMCells,
       "caviHEgrXmtClp0Cells": caviHEgrXmtClp0Cells,
       "caviHEgrXmtClp1Cells": caviHEgrXmtClp1Cells,
       "caviHighEgrRcvClp0Cells": caviHighEgrRcvClp0Cells,
       "caviHighEgrRcvClp1Cells": caviHighEgrRcvClp1Cells,
       "caviHighEgrClp0DiscCells": caviHighEgrClp0DiscCells,
       "caviHighEgrClp1DiscCells": caviHighEgrClp1DiscCells,
       "caviHighEgrXmtClp0Cells": caviHighEgrXmtClp0Cells,
       "caviHighEgrXmtClp1Cells": caviHighEgrXmtClp1Cells,
       "caviHEgrRcvClp0Cells": caviHEgrRcvClp0Cells,
       "caviHEgrRcvClp1Cells": caviHEgrRcvClp1Cells,
       "caviHEgrClp0DiscCells": caviHEgrClp0DiscCells,
       "caviHEgrClp1DiscCells": caviHEgrClp1DiscCells,
       "caviEgressIntervalTable": caviEgressIntervalTable,
       "caviEgressIntervalEntry": caviEgressIntervalEntry,
       "caviEgressIntervalNumber": caviEgressIntervalNumber,
       "caviIntEgrRcvClp0Cells": caviIntEgrRcvClp0Cells,
       "caviIntEgrRcvClp1Cells": caviIntEgrRcvClp1Cells,
       "caviIntEgrClp0DiscCells": caviIntEgrClp0DiscCells,
       "caviIntEgrClp1DiscCells": caviIntEgrClp1DiscCells,
       "caviIntEgrXmtClp0Cells": caviIntEgrXmtClp0Cells,
       "caviIntEgrXmtClp1Cells": caviIntEgrXmtClp1Cells,
       "caviIntEgrRcvOAMCells": caviIntEgrRcvOAMCells,
       "caviIntEgrRMCells": caviIntEgrRMCells,
       "caviIntEgrXmtEFCICells": caviIntEgrXmtEFCICells,
       "caviIntEgrRcvEFCICells": caviIntEgrRcvEFCICells,
       "caviIntEgrXmtOAMCells": caviIntEgrXmtOAMCells,
       "caviHighIntEgrRcvClp0Cells": caviHighIntEgrRcvClp0Cells,
       "caviHighIntEgrRcvClp1Cells": caviHighIntEgrRcvClp1Cells,
       "caviHighIntEgrClp0DiscCells": caviHighIntEgrClp0DiscCells,
       "caviHighIntEgrClp1DiscCells": caviHighIntEgrClp1DiscCells,
       "caviHighIntEgrXmtClp0Cells": caviHighIntEgrXmtClp0Cells,
       "caviHighIntEgrXmtClp1Cells": caviHighIntEgrXmtClp1Cells,
       "caviHIntEgrRcvClp0Cells": caviHIntEgrRcvClp0Cells,
       "caviHIntEgrRcvClp1Cells": caviHIntEgrRcvClp1Cells,
       "caviHIntEgrClp0DiscCells": caviHIntEgrClp0DiscCells,
       "caviHIntEgrClp1DiscCells": caviHIntEgrClp1DiscCells,
       "caviHIntEgrXmtClp0Cells": caviHIntEgrXmtClp0Cells,
       "caviHIntEgrXmtClp1Cells": caviHIntEgrXmtClp1Cells,
       "caviStatIngressTable": caviStatIngressTable,
       "caviStatIngressEntry": caviStatIngressEntry,
       "caviIngRcvClp0Cells": caviIngRcvClp0Cells,
       "caviIngRcvClp1Cells": caviIngRcvClp1Cells,
       "caviIngClp0DiscCells": caviIngClp0DiscCells,
       "caviIngClp1DiscCells": caviIngClp1DiscCells,
       "caviIngXmtClp0Cells": caviIngXmtClp0Cells,
       "caviIngXmtClp1Cells": caviIngXmtClp1Cells,
       "caviIngRcvOAMCells": caviIngRcvOAMCells,
       "caviIngRMCells": caviIngRMCells,
       "caviIngXmtEFCICells": caviIngXmtEFCICells,
       "caviIngRcvEFCICells": caviIngRcvEFCICells,
       "caviIngXmtOAMCells": caviIngXmtOAMCells,
       "caviHIngRcvClp0Cells": caviHIngRcvClp0Cells,
       "caviHIngRcvClp1Cells": caviHIngRcvClp1Cells,
       "caviHighIngRcvClp0Cells": caviHighIngRcvClp0Cells,
       "caviHighIngRcvClp1Cells": caviHighIngRcvClp1Cells,
       "caviHighIngClp0DiscCells": caviHighIngClp0DiscCells,
       "caviHighIngClp1DiscCells": caviHighIngClp1DiscCells,
       "caviHighIngXmtClp0Cells": caviHighIngXmtClp0Cells,
       "caviHighIngXmtClp1Cells": caviHighIngXmtClp1Cells,
       "caviHIngClp0DiscCells": caviHIngClp0DiscCells,
       "caviHIngClp1DiscCells": caviHIngClp1DiscCells,
       "caviHIngXmtClp0Cells": caviHIngXmtClp0Cells,
       "caviHIngXmtClp1Cells": caviHIngXmtClp1Cells,
       "caviIngressIntervalTable": caviIngressIntervalTable,
       "caviIngressIntervalEntry": caviIngressIntervalEntry,
       "caviIngressIntervalNumber": caviIngressIntervalNumber,
       "caviIntIngRcvClp0Cells": caviIntIngRcvClp0Cells,
       "caviIntIngRcvClp1Cells": caviIntIngRcvClp1Cells,
       "caviIntIngClp0DiscCells": caviIntIngClp0DiscCells,
       "caviIntIngClp1DiscCells": caviIntIngClp1DiscCells,
       "caviIntIngXmtClp0Cells": caviIntIngXmtClp0Cells,
       "caviIntIngXmtClp1Cells": caviIntIngXmtClp1Cells,
       "caviIntIngRcvOAMCells": caviIntIngRcvOAMCells,
       "caviIntIngRMCells": caviIntIngRMCells,
       "caviIntIngXmtEFCICells": caviIntIngXmtEFCICells,
       "caviIntIngRcvEFCICells": caviIntIngRcvEFCICells,
       "caviIntIngXmtOAMCells": caviIntIngXmtOAMCells,
       "caviHighIntIngRcvClp0Cells": caviHighIntIngRcvClp0Cells,
       "caviHighIntIngRcvClp1Cells": caviHighIntIngRcvClp1Cells,
       "caviHighIntIngClp0DiscCells": caviHighIntIngClp0DiscCells,
       "caviHighIntIngClp1DiscCells": caviHighIntIngClp1DiscCells,
       "caviHighIntIngXmtClp0Cells": caviHighIntIngXmtClp0Cells,
       "caviHighIntIngXmtClp1Cells": caviHighIntIngXmtClp1Cells,
       "caviHIntIngRcvClp0Cells": caviHIntIngRcvClp0Cells,
       "caviHIntIngRcvClp1Cells": caviHIntIngRcvClp1Cells,
       "caviHIntIngClp0DiscCells": caviHIntIngClp0DiscCells,
       "caviHIntIngClp1DiscCells": caviHIntIngClp1DiscCells,
       "caviHIntIngXmtClp0Cells": caviHIntIngXmtClp0Cells,
       "caviHIntIngXmtClp1Cells": caviHIntIngXmtClp1Cells,
       "caviMIBConformance": caviMIBConformance,
       "caviMIBCompliances": caviMIBCompliances,
       "caviMIBCompliance": caviMIBCompliance,
       "caviMIBComplianceRev1": caviMIBComplianceRev1,
       "caviMIBComplianceRev2": caviMIBComplianceRev2,
       "caviMIBComplianceRev3": caviMIBComplianceRev3,
       "caviMIBGroups": caviMIBGroups,
       "caviMIBGroup": caviMIBGroup,
       "caviEgressStatMIBGroup": caviEgressStatMIBGroup,
       "caviEgressHighSpeedStatMIBGroup": caviEgressHighSpeedStatMIBGroup,
       "caviEgressIntervalMIBGroup": caviEgressIntervalMIBGroup,
       "caviIngressStatMIBGroup": caviIngressStatMIBGroup,
       "caviIngressHighSpeedStatMIBGroup": caviIngressHighSpeedStatMIBGroup,
       "caviMIBGroupRev1": caviMIBGroupRev1,
       "caviEgressStatMIBGroup1": caviEgressStatMIBGroup1,
       "caviEgressHighSpeedStatMIBGroup1": caviEgressHighSpeedStatMIBGroup1,
       "caviEgressIntervalMIBGroup1": caviEgressIntervalMIBGroup1,
       "caviIngressStatMIBGroup1": caviIngressStatMIBGroup1,
       "caviIngHighSpeedStatMIBGroup1": caviIngHighSpeedStatMIBGroup1,
       "caviIngressIntervalStatMIBGroup": caviIngressIntervalStatMIBGroup,
       "caviIngHighSpeedStatMIBGroup2": caviIngHighSpeedStatMIBGroup2}
)
