# SNMP MIB module (CISCO-WAN-CES-CONN-STAT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-CES-CONN-STAT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:04 2026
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

(cesmChan,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "cesmChan")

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

ciscoWanCesConnStatMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 43)
)
if mibBuilder.loadTexts:
    ciscoWanCesConnStatMIB.setRevisions(
        ("2002-12-24 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanCesConnStatMIB.setLastUpdated("200212240000Z")
if mibBuilder.loadTexts:
    ciscoWanCesConnStatMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanCesConnStatMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanCesConnStatMIB.setDescription("The MIB module to provide CES Connections statistics. This MIB is supported in Circuit Emulation Service Modules(CESM) in MGX82xx, MGX88xx products. The channels and connections are used interchangeably in this mib. Terminologies Used: PXM : Processor Switch Service Module. This is the controller card used in MGX switches. CESM : Circuit Emulation Service Module. The Card supporting Circuit Emulation Service.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CesmChanCntGrp_ObjectIdentity = ObjectIdentity
cesmChanCntGrp = _CesmChanCntGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2)
)
_CesmChanCntGrpTable_Object = MibTable
cesmChanCntGrpTable = _CesmChanCntGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cesmChanCntGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanCntGrpTable.setDescription("The statistics table for CES connections. For every entry in cesmChanCnfGrpTable, there will be an entry in this table.")
_CesmChanCntGrpEntry_Object = MibTableRow
cesmChanCntGrpEntry = _CesmChanCntGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1)
)
cesmChanCntGrpEntry.setIndexNames(
    (0, "CISCO-WAN-CES-CONN-STAT-MIB", "cesCntChanNum"),
)
if mibBuilder.loadTexts:
    cesmChanCntGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanCntGrpEntry.setDescription(" An entry in the CES connection statistics table.")


class _CesCntChanNum_Type(Integer32):
    """Custom type cesCntChanNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 2064),
    )


_CesCntChanNum_Type.__name__ = "Integer32"
_CesCntChanNum_Object = MibTableColumn
cesCntChanNum = _CesCntChanNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 1),
    _CesCntChanNum_Type()
)
cesCntChanNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesCntChanNum.setStatus("current")
if mibBuilder.loadTexts:
    cesCntChanNum.setReference("CISCO-WAN-CES-CONN-MIB.my")
if mibBuilder.loadTexts:
    cesCntChanNum.setDescription("This object identifies the channel number of the CESM channel. The value for this object is same as the value specified in 'cesCnfChanNum'.")


class _CesChanState_Type(Integer32):
    """Custom type cesChanState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("notConfigured", 1),
          ("okay", 2),
          ("alarm", 3),
          ("failed", 4))
    )


_CesChanState_Type.__name__ = "Integer32"
_CesChanState_Object = MibTableColumn
cesChanState = _CesChanState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 2),
    _CesChanState_Type()
)
cesChanState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesChanState.setStatus("current")
if mibBuilder.loadTexts:
    cesChanState.setDescription("This object indicates the channel/connection status. The possible value(s) are : notConfigured (1) : Channel is not configured okay (2) : channel is ok alarm (3) : channel is in alarm. The connection segment is not broken. failed (4) : channel is failed. The connection segment is broken. This value is applicable when PXM running PNNI Control Software.")


class _CesXmtATMState_Type(Integer32):
    """Custom type cesXmtATMState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("normal", 2),
          ("sendingAIS", 3),
          ("sendingFERF", 4))
    )


_CesXmtATMState_Type.__name__ = "Integer32"
_CesXmtATMState_Object = MibTableColumn
cesXmtATMState = _CesXmtATMState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 3),
    _CesXmtATMState_Type()
)
cesXmtATMState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesXmtATMState.setStatus("current")
if mibBuilder.loadTexts:
    cesXmtATMState.setDescription("This object indicates the transmit state of channel on the ATM side (towards the network). The possible value(s) are : other(1) : values other than mentioned below. normal(2) : Channel is ok. sendingAIS(3) : Sending AIS signal sendingFERF(4): Sending FERF.")


class _CesRcvATMState_Type(Integer32):
    """Custom type cesRcvATMState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("normal", 2),
          ("receivingAIS", 3),
          ("receivingFERF", 4))
    )


_CesRcvATMState_Type.__name__ = "Integer32"
_CesRcvATMState_Object = MibTableColumn
cesRcvATMState = _CesRcvATMState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 4),
    _CesRcvATMState_Type()
)
cesRcvATMState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRcvATMState.setStatus("current")
if mibBuilder.loadTexts:
    cesRcvATMState.setDescription("This variable indicates the receive state of channel on the ATM side (from the network). The possible value(s) are : other(1) : values other than mentioned below. normal(2) : Channel is ok. receivingAIS (3) : receiving AIS signal receivingFERF(4) : receiving FERF.")


class _CesCellLossStatus_Type(Integer32):
    """Custom type cesCellLossStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noLoss", 1),
          ("loss", 2))
    )


_CesCellLossStatus_Type.__name__ = "Integer32"
_CesCellLossStatus_Object = MibTableColumn
cesCellLossStatus = _CesCellLossStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 5),
    _CesCellLossStatus_Type()
)
cesCellLossStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesCellLossStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesCellLossStatus.setDescription("When cells are lost for the CellLossIntegrationPeriod the value is set to loss ( 2). when cells are no longer lost, the value is set to noLoss(1).")
_CesReassCells_Type = Counter32
_CesReassCells_Object = MibTableColumn
cesReassCells = _CesReassCells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 6),
    _CesReassCells_Type()
)
cesReassCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesReassCells.setStatus("current")
if mibBuilder.loadTexts:
    cesReassCells.setDescription("The number of cells played out to T1/E1/T3E3 interface. It excludes cells that were discarded for any reason.")
_CesGenCells_Type = Counter32
_CesGenCells_Object = MibTableColumn
cesGenCells = _CesGenCells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 7),
    _CesGenCells_Type()
)
cesGenCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesGenCells.setStatus("current")
if mibBuilder.loadTexts:
    cesGenCells.setDescription("The number of cells generated from T1/E1/T3E3 interface and sent towards network.")
_CesHdrErrors_Type = Counter32
_CesHdrErrors_Object = MibTableColumn
cesHdrErrors = _CesHdrErrors_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 8),
    _CesHdrErrors_Type()
)
cesHdrErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesHdrErrors.setStatus("current")
if mibBuilder.loadTexts:
    cesHdrErrors.setDescription("The number of AAL-1 header errors detected and possibly corrected. Header errors include correctable and uncor- rectable CRC, plus bad parity.")
_CesPointerReframes_Type = Counter32
_CesPointerReframes_Object = MibTableColumn
cesPointerReframes = _CesPointerReframes_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 9),
    _CesPointerReframes_Type()
)
cesPointerReframes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPointerReframes.setStatus("current")
if mibBuilder.loadTexts:
    cesPointerReframes.setDescription("The number of events in which the AAL1 reassembler found that an SDT pointer is not where it is expected and the and the pointer must be reacquired. Not supported in CESM-8P due to limitation in AAL1 SAR. Not applicable for CESM-4T1/E1 and CESM-T3/E3")
_CesLostCells_Type = Counter32
_CesLostCells_Object = MibTableColumn
cesLostCells = _CesLostCells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 10),
    _CesLostCells_Type()
)
cesLostCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesLostCells.setStatus("current")
if mibBuilder.loadTexts:
    cesLostCells.setDescription("The number of cells lost in egress direction due to AAL 1 header errors and missing cells.")
_CesBufUnderflows_Type = Counter32
_CesBufUnderflows_Object = MibTableColumn
cesBufUnderflows = _CesBufUnderflows_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 11),
    _CesBufUnderflows_Type()
)
cesBufUnderflows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesBufUnderflows.setStatus("current")
if mibBuilder.loadTexts:
    cesBufUnderflows.setDescription("The number of buffer underflows in Egress direction Not supported in CESM-8P due limitation in AAL1 SAR.")
_CesBufOverflows_Type = Counter32
_CesBufOverflows_Object = MibTableColumn
cesBufOverflows = _CesBufOverflows_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 12),
    _CesBufOverflows_Type()
)
cesBufOverflows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesBufOverflows.setStatus("current")
if mibBuilder.loadTexts:
    cesBufOverflows.setDescription("The number of buffer overflows in Egress direction Not supported in CESM-8P due to limitation in AAL1 SAR.")
_CesIngrDiscardedBytes_Type = Counter32
_CesIngrDiscardedBytes_Object = MibTableColumn
cesIngrDiscardedBytes = _CesIngrDiscardedBytes_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 13),
    _CesIngrDiscardedBytes_Type()
)
cesIngrDiscardedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesIngrDiscardedBytes.setStatus("current")
if mibBuilder.loadTexts:
    cesIngrDiscardedBytes.setDescription("The number of bytes discarded due to shelf alarm in ingress direction from port data. Not supported in CESM-8P.")
_CesUflowInsCells_Type = Counter32
_CesUflowInsCells_Object = MibTableColumn
cesUflowInsCells = _CesUflowInsCells_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 14),
    _CesUflowInsCells_Type()
)
cesUflowInsCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesUflowInsCells.setStatus("current")
if mibBuilder.loadTexts:
    cesUflowInsCells.setDescription("The number of All 1's cells inserted in case of Egress Buffer Underflow Not supported in CESM-8P.")
_CesOflowDropBytes_Type = Counter32
_CesOflowDropBytes_Object = MibTableColumn
cesOflowDropBytes = _CesOflowDropBytes_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 15),
    _CesOflowDropBytes_Type()
)
cesOflowDropBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesOflowDropBytes.setStatus("current")
if mibBuilder.loadTexts:
    cesOflowDropBytes.setDescription("The number of bytes discarded in Egress direction because of Egress buffer overflow Not supported in CESM-8P.")
_CesCellSeqMismatchCnt_Type = Counter32
_CesCellSeqMismatchCnt_Object = MibTableColumn
cesCellSeqMismatchCnt = _CesCellSeqMismatchCnt_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 16),
    _CesCellSeqMismatchCnt_Type()
)
cesCellSeqMismatchCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesCellSeqMismatchCnt.setStatus("current")
if mibBuilder.loadTexts:
    cesCellSeqMismatchCnt.setDescription("The number of times SAR received a valid out of sequence AAL-1 cell from CellBus.")


class _CounterClrButton_Type(Integer32):
    """Custom type counterClrButton based on Integer32"""
    defaultValue = 1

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


_CounterClrButton_Type.__name__ = "Integer32"
_CounterClrButton_Object = MibTableColumn
counterClrButton = _CounterClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 17),
    _CounterClrButton_Type()
)
counterClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    counterClrButton.setStatus("current")
if mibBuilder.loadTexts:
    counterClrButton.setDescription("This object is used for clearing the counters in this table. If set to resetCounters(2), then counters will be cleared.")
_CesChanSecUptime_Type = Counter32
_CesChanSecUptime_Object = MibTableColumn
cesChanSecUptime = _CesChanSecUptime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 18),
    _CesChanSecUptime_Type()
)
cesChanSecUptime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesChanSecUptime.setStatus("current")
if mibBuilder.loadTexts:
    cesChanSecUptime.setDescription("The number of seconds channel is in service This object is only applicable for CESM-8P.")


class _CesChanSignalingStatus_Type(Integer32):
    """Custom type cesChanSignalingStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("off-hook", 1),
          ("on-hook", 2))
    )


_CesChanSignalingStatus_Type.__name__ = "Integer32"
_CesChanSignalingStatus_Object = MibTableColumn
cesChanSignalingStatus = _CesChanSignalingStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 19),
    _CesChanSignalingStatus_Type()
)
cesChanSignalingStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesChanSignalingStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesChanSignalingStatus.setDescription("This variable indicates the connection signalling status Connection will be in Idle suppression mode if it in on-hook. Not applicable for T3E3 and CESM-4P.")


class _CesChanStatusBitMap_Type(Integer32):
    """Custom type cesChanStatusBitMap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CesChanStatusBitMap_Type.__name__ = "Integer32"
_CesChanStatusBitMap_Object = MibTableColumn
cesChanStatusBitMap = _CesChanStatusBitMap_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 2, 1, 1, 20),
    _CesChanStatusBitMap_Type()
)
cesChanStatusBitMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesChanStatusBitMap.setStatus("current")
if mibBuilder.loadTexts:
    cesChanStatusBitMap.setDescription("This variable indicates the consolidated bit map of the channel alarm state. Individual bit positions are as defined below. Bit position Fail/Alarm Reason ------------ ---------- ------ 0 Alarm Reserved 1 Alarm n/w side AIS/RDI Rx 2 Fail Conditioned(A bit from n/w) 3 Alarm Reserved 4 Fail Reserved 5 Fail Reserved 6 Alarm Reserved 7 Alarm Cell loss alarm Fail bitmap mask : 0x34 Alarm bitmap mask: 0xCB This object is not applicable to MGX Release 1.x.")
_CwcConnStatMIBConformance_ObjectIdentity = ObjectIdentity
cwcConnStatMIBConformance = _CwcConnStatMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 43, 2)
)
_CwcConnStatMIBGroups_ObjectIdentity = ObjectIdentity
cwcConnStatMIBGroups = _CwcConnStatMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 43, 2, 1)
)
_CwcConnStatMIBCompliances_ObjectIdentity = ObjectIdentity
cwcConnStatMIBCompliances = _CwcConnStatMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 43, 2, 2)
)

# Managed Objects groups

cwcConnGenStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 43, 2, 1, 1)
)
cwcConnGenStatsGroup.setObjects(
      *(("CISCO-WAN-CES-CONN-STAT-MIB", "cesCntChanNum"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesChanState"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesXmtATMState"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesRcvATMState"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesCellLossStatus"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesReassCells"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesGenCells"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesHdrErrors"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesPointerReframes"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesLostCells"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesBufUnderflows"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesBufOverflows"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesIngrDiscardedBytes"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesUflowInsCells"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesOflowDropBytes"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesCellSeqMismatchCnt"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "counterClrButton"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesChanSecUptime"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesChanSignalingStatus"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesChanStatusBitMap"))
)
if mibBuilder.loadTexts:
    cwcConnGenStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwcConnGenStatsGroup.setDescription("The objects related to Circuit Emulation connection statistics applicable for multiple cards(Service Modules).")

cwcConnStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 43, 2, 1, 2)
)
cwcConnStatsGroup.setObjects(
      *(("CISCO-WAN-CES-CONN-STAT-MIB", "cesPointerReframes"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesBufUnderflows"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesBufOverflows"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesIngrDiscardedBytes"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesUflowInsCells"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cesOflowDropBytes"))
)
if mibBuilder.loadTexts:
    cwcConnStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwcConnStatsGroup.setDescription("The objects related to Circuit Emulation connection statistics applicable for few cards(Service Module).")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwcConnStatCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 43, 2, 2, 1)
)
cwcConnStatCompliance.setObjects(
      *(("CISCO-WAN-CES-CONN-STAT-MIB", "cwcConnGenStatsGroup"),
        ("CISCO-WAN-CES-CONN-STAT-MIB", "cwcConnStatsGroup"))
)
if mibBuilder.loadTexts:
    cwcConnStatCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwcConnStatCompliance.setDescription("The compliance statement for broad band interface Connection Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-CES-CONN-STAT-MIB",
    **{"cesmChanCntGrp": cesmChanCntGrp,
       "cesmChanCntGrpTable": cesmChanCntGrpTable,
       "cesmChanCntGrpEntry": cesmChanCntGrpEntry,
       "cesCntChanNum": cesCntChanNum,
       "cesChanState": cesChanState,
       "cesXmtATMState": cesXmtATMState,
       "cesRcvATMState": cesRcvATMState,
       "cesCellLossStatus": cesCellLossStatus,
       "cesReassCells": cesReassCells,
       "cesGenCells": cesGenCells,
       "cesHdrErrors": cesHdrErrors,
       "cesPointerReframes": cesPointerReframes,
       "cesLostCells": cesLostCells,
       "cesBufUnderflows": cesBufUnderflows,
       "cesBufOverflows": cesBufOverflows,
       "cesIngrDiscardedBytes": cesIngrDiscardedBytes,
       "cesUflowInsCells": cesUflowInsCells,
       "cesOflowDropBytes": cesOflowDropBytes,
       "cesCellSeqMismatchCnt": cesCellSeqMismatchCnt,
       "counterClrButton": counterClrButton,
       "cesChanSecUptime": cesChanSecUptime,
       "cesChanSignalingStatus": cesChanSignalingStatus,
       "cesChanStatusBitMap": cesChanStatusBitMap,
       "ciscoWanCesConnStatMIB": ciscoWanCesConnStatMIB,
       "cwcConnStatMIBConformance": cwcConnStatMIBConformance,
       "cwcConnStatMIBGroups": cwcConnStatMIBGroups,
       "cwcConnGenStatsGroup": cwcConnGenStatsGroup,
       "cwcConnStatsGroup": cwcConnStatsGroup,
       "cwcConnStatMIBCompliances": cwcConnStatMIBCompliances,
       "cwcConnStatCompliance": cwcConnStatCompliance}
)
