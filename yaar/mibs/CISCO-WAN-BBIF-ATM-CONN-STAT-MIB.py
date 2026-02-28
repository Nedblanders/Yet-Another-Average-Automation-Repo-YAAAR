# SNMP MIB module (CISCO-WAN-BBIF-ATM-CONN-STAT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-BBIF-ATM-CONN-STAT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:41 2026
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

(bbChanCntGrp,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "bbChanCntGrp")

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

ciscoWanBbifAtmConnStatMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 36)
)
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnStatMIB.setRevisions(
        ("2002-10-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnStatMIB.setLastUpdated("200210180000Z")
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnStatMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnStatMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnStatMIB.setDescription("This MIB module contains ATM Connection related real time statistical counter objects. The ATM connections are applicable to PXM1 service module. in MGX82xx products. Logical Channel refers to ATM Connection(or connection end point). Terminologies used: broadband interface - Logical port on PXM1. SCR - Sustained Cell Rate BT - Burst Tolerance PCR - Peak Cell Rate CDVT - Cell Delay Transfer Variance Tolerance GCRA - The Generic Cell Rate Algorithm(GCRA) is used to define comformance with repect to the traffic contract. For each cell arrival, the GCRA determines whether the cell conforms to the traffic contract of the connection. GCRA1 - GCRA Bucket 1. For CBR and UBR connections, only GCRA-1 is needed to check for PCR, CDVT Conformance. GCRA2 - GCRA Bucket 2. For VBR and ABR Connections, GCRA-1 is needed to check for PCR, CDVT conformance and GCRA-2 for SCR, BT Conformance. EFCI - Explicit Forward Congestion Indication. QE - Queue Engine(QE). This ASIC Provides the traffic management functions related to VC queues, QoS queues and interface queues. This management function is performed for both directions of traffic(ingress, egress). ingress - ingress traffic is defined as data flowing toward the switch fabric. Ingress data can come from either the Service Modules through the backplane or the PXM1 Uplink back card. egress - Egress traffic is defined as data flowing away from the switch fabric.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_BbChanCntGrpTable_Object = MibTable
bbChanCntGrpTable = _BbChanCntGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1)
)
if mibBuilder.loadTexts:
    bbChanCntGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    bbChanCntGrpTable.setDescription("This is the broadband channel statistics table.")
_BbChanCntGrpEntry_Object = MibTableRow
bbChanCntGrpEntry = _BbChanCntGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1)
)
bbChanCntGrpEntry.setIndexNames(
    (0, "CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanCntNum"),
)
if mibBuilder.loadTexts:
    bbChanCntGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    bbChanCntGrpEntry.setDescription("An entry for statistics on logical channel. Each entry contains statistics for an ATM connection on broadband interface.")


class _BbChanCntNum_Type(Integer32):
    """Custom type bbChanCntNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 4111),
    )


_BbChanCntNum_Type.__name__ = "Integer32"
_BbChanCntNum_Object = MibTableColumn
bbChanCntNum = _BbChanCntNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 1),
    _BbChanCntNum_Type()
)
bbChanCntNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanCntNum.setStatus("current")
if mibBuilder.loadTexts:
    bbChanCntNum.setReference("bbChanCnfNum is defined in CISCO-WAN-BBIF-ATM-CONN-MIB.")
if mibBuilder.loadTexts:
    bbChanCntNum.setDescription("This object identifies the logical channel number. The value for this object must be same as the value of 'bbChanCnfNum' from bbChanCnfGrpTable.")
_BbChanRcvClp0Cells_Type = Counter32
_BbChanRcvClp0Cells_Object = MibTableColumn
bbChanRcvClp0Cells = _BbChanRcvClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 2),
    _BbChanRcvClp0Cells_Type()
)
bbChanRcvClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanRcvClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRcvClp0Cells.setDescription("CLP_0 Cells Received from broadband interface.")
_BbChanRcvClp1Cells_Type = Counter32
_BbChanRcvClp1Cells_Object = MibTableColumn
bbChanRcvClp1Cells = _BbChanRcvClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 3),
    _BbChanRcvClp1Cells_Type()
)
bbChanRcvClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanRcvClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRcvClp1Cells.setDescription("CLP_1 Cells Received from broadband interface.")
_BbChanNonConformCellsAtGcra1Policer_Type = Counter32
_BbChanNonConformCellsAtGcra1Policer_Object = MibTableColumn
bbChanNonConformCellsAtGcra1Policer = _BbChanNonConformCellsAtGcra1Policer_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 4),
    _BbChanNonConformCellsAtGcra1Policer_Type()
)
bbChanNonConformCellsAtGcra1Policer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanNonConformCellsAtGcra1Policer.setStatus("current")
if mibBuilder.loadTexts:
    bbChanNonConformCellsAtGcra1Policer.setDescription("This object provides a count of the nonconforming cells that are received at the first policing point(GCRA1 policer).")
_BbChanNonConformCellsAtGcra2Policer_Type = Counter32
_BbChanNonConformCellsAtGcra2Policer_Object = MibTableColumn
bbChanNonConformCellsAtGcra2Policer = _BbChanNonConformCellsAtGcra2Policer_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 5),
    _BbChanNonConformCellsAtGcra2Policer_Type()
)
bbChanNonConformCellsAtGcra2Policer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanNonConformCellsAtGcra2Policer.setStatus("current")
if mibBuilder.loadTexts:
    bbChanNonConformCellsAtGcra2Policer.setDescription("This object provides a count of the nonconforming cells that are received at the second policing point(GCRA2 policer).")
_BbChanRcvEOFCells_Type = Counter32
_BbChanRcvEOFCells_Object = MibTableColumn
bbChanRcvEOFCells = _BbChanRcvEOFCells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 6),
    _BbChanRcvEOFCells_Type()
)
bbChanRcvEOFCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanRcvEOFCells.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRcvEOFCells.setDescription("This object provides count of End Of Frame(EOF) cells that are received.")
_BbChanDscdClp0Cells_Type = Counter32
_BbChanDscdClp0Cells_Object = MibTableColumn
bbChanDscdClp0Cells = _BbChanDscdClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 7),
    _BbChanDscdClp0Cells_Type()
)
bbChanDscdClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanDscdClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    bbChanDscdClp0Cells.setDescription("This object provides a count of the CLP equal to 0 that are received and then discarded.")
_BbChanDscdClp1Cells_Type = Counter32
_BbChanDscdClp1Cells_Object = MibTableColumn
bbChanDscdClp1Cells = _BbChanDscdClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 8),
    _BbChanDscdClp1Cells_Type()
)
bbChanDscdClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanDscdClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    bbChanDscdClp1Cells.setDescription("This object provides a count of the CLP equal to 1 that are received and then discarded.")
_BbChanRcvCellsSent_Type = Counter32
_BbChanRcvCellsSent_Object = MibTableColumn
bbChanRcvCellsSent = _BbChanRcvCellsSent_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 9),
    _BbChanRcvCellsSent_Type()
)
bbChanRcvCellsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanRcvCellsSent.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRcvCellsSent.setDescription("Number of cells received from broadband interface and sent out of the Queue Engine(QE device).")
_BbChanXmtClp0Cells_Type = Counter32
_BbChanXmtClp0Cells_Object = MibTableColumn
bbChanXmtClp0Cells = _BbChanXmtClp0Cells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 10),
    _BbChanXmtClp0Cells_Type()
)
bbChanXmtClp0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanXmtClp0Cells.setStatus("current")
if mibBuilder.loadTexts:
    bbChanXmtClp0Cells.setDescription("This object provides count of Number of cells with EFCI=0 that are transmitted.")
_BbChanXmtClp1Cells_Type = Counter32
_BbChanXmtClp1Cells_Object = MibTableColumn
bbChanXmtClp1Cells = _BbChanXmtClp1Cells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 11),
    _BbChanXmtClp1Cells_Type()
)
bbChanXmtClp1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanXmtClp1Cells.setStatus("current")
if mibBuilder.loadTexts:
    bbChanXmtClp1Cells.setDescription("This object provides count of Number of cells with EFCI set that are transmitted.")
_BbChanDscdClpZeroCellsToPort_Type = Counter32
_BbChanDscdClpZeroCellsToPort_Object = MibTableColumn
bbChanDscdClpZeroCellsToPort = _BbChanDscdClpZeroCellsToPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 12),
    _BbChanDscdClpZeroCellsToPort_Type()
)
bbChanDscdClpZeroCellsToPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanDscdClpZeroCellsToPort.setStatus("current")
if mibBuilder.loadTexts:
    bbChanDscdClpZeroCellsToPort.setDescription("Number of CLP = 0 cells discarded before transmitted to broadband interface.")
_BbChanDscdClpOneCellsToPort_Type = Counter32
_BbChanDscdClpOneCellsToPort_Object = MibTableColumn
bbChanDscdClpOneCellsToPort = _BbChanDscdClpOneCellsToPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 13),
    _BbChanDscdClpOneCellsToPort_Type()
)
bbChanDscdClpOneCellsToPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanDscdClpOneCellsToPort.setStatus("current")
if mibBuilder.loadTexts:
    bbChanDscdClpOneCellsToPort.setDescription("Number of CLP = 1 cells discarded before transmitted to broadband interface.")


class _BbChanCntClrButton_Type(Integer32):
    """Custom type bbChanCntClrButton based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noAction", 1),
          ("resetCounters", 2))
    )


_BbChanCntClrButton_Type.__name__ = "Integer32"
_BbChanCntClrButton_Object = MibTableColumn
bbChanCntClrButton = _BbChanCntClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 3, 1, 1, 14),
    _BbChanCntClrButton_Type()
)
bbChanCntClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanCntClrButton.setStatus("current")
if mibBuilder.loadTexts:
    bbChanCntClrButton.setDescription("Writing a value of 2 resets all the counters.")
_CwbAtmConnStatMIBConformance_ObjectIdentity = ObjectIdentity
cwbAtmConnStatMIBConformance = _CwbAtmConnStatMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 36, 2)
)
_CwbAtmConnStatMIBGroups_ObjectIdentity = ObjectIdentity
cwbAtmConnStatMIBGroups = _CwbAtmConnStatMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 36, 2, 1)
)
_CwbAtmConnStatMIBCompliances_ObjectIdentity = ObjectIdentity
cwbAtmConnStatMIBCompliances = _CwbAtmConnStatMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 36, 2, 2)
)

# Managed Objects groups

cwbAtmConnStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 36, 2, 1, 1)
)
cwbAtmConnStatsGroup.setObjects(
      *(("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanCntNum"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanRcvClp0Cells"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanRcvClp1Cells"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanNonConformCellsAtGcra1Policer"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanNonConformCellsAtGcra2Policer"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanRcvEOFCells"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanDscdClp0Cells"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanDscdClp1Cells"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanRcvCellsSent"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanXmtClp0Cells"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanXmtClp1Cells"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanDscdClpZeroCellsToPort"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanDscdClpOneCellsToPort"),
        ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "bbChanCntClrButton"))
)
if mibBuilder.loadTexts:
    cwbAtmConnStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwbAtmConnStatsGroup.setDescription("The objects related to broadband interface connection statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwbAtmConnStatCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 36, 2, 2, 1)
)
cwbAtmConnStatCompliance.setObjects(
    ("CISCO-WAN-BBIF-ATM-CONN-STAT-MIB", "cwbAtmConnStatsGroup")
)
if mibBuilder.loadTexts:
    cwbAtmConnStatCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwbAtmConnStatCompliance.setDescription("The compliance statement for broadband interface Connection Statstics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-BBIF-ATM-CONN-STAT-MIB",
    **{"bbChanCntGrpTable": bbChanCntGrpTable,
       "bbChanCntGrpEntry": bbChanCntGrpEntry,
       "bbChanCntNum": bbChanCntNum,
       "bbChanRcvClp0Cells": bbChanRcvClp0Cells,
       "bbChanRcvClp1Cells": bbChanRcvClp1Cells,
       "bbChanNonConformCellsAtGcra1Policer": bbChanNonConformCellsAtGcra1Policer,
       "bbChanNonConformCellsAtGcra2Policer": bbChanNonConformCellsAtGcra2Policer,
       "bbChanRcvEOFCells": bbChanRcvEOFCells,
       "bbChanDscdClp0Cells": bbChanDscdClp0Cells,
       "bbChanDscdClp1Cells": bbChanDscdClp1Cells,
       "bbChanRcvCellsSent": bbChanRcvCellsSent,
       "bbChanXmtClp0Cells": bbChanXmtClp0Cells,
       "bbChanXmtClp1Cells": bbChanXmtClp1Cells,
       "bbChanDscdClpZeroCellsToPort": bbChanDscdClpZeroCellsToPort,
       "bbChanDscdClpOneCellsToPort": bbChanDscdClpOneCellsToPort,
       "bbChanCntClrButton": bbChanCntClrButton,
       "ciscoWanBbifAtmConnStatMIB": ciscoWanBbifAtmConnStatMIB,
       "cwbAtmConnStatMIBConformance": cwbAtmConnStatMIBConformance,
       "cwbAtmConnStatMIBGroups": cwbAtmConnStatMIBGroups,
       "cwbAtmConnStatsGroup": cwbAtmConnStatsGroup,
       "cwbAtmConnStatMIBCompliances": cwbAtmConnStatMIBCompliances,
       "cwbAtmConnStatCompliance": cwbAtmConnStatCompliance}
)
