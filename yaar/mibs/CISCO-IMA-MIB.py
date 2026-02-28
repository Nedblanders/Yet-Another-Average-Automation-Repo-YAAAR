# SNMP MIB module (CISCO-IMA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IMA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:47 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(MilliSeconds,
 imaGroupEntry,
 imaGroupIndex,
 imaLinkEntry,
 imaLinkIfIndex) = mibBuilder.importSymbols(
    "IMA-MIB",
    "MilliSeconds",
    "imaGroupEntry",
    "imaGroupIndex",
    "imaLinkEntry",
    "imaLinkIfIndex")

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

ciscoImaMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 235)
)
if mibBuilder.loadTexts:
    ciscoImaMIB.setRevisions(
        ("2003-03-26 00:00",
         "2002-05-02 00:00")
    )
if mibBuilder.loadTexts:
    ciscoImaMIB.setLastUpdated("200303260000Z")
if mibBuilder.loadTexts:
    ciscoImaMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoImaMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoImaMIB.setDescription("The MIB module describes Cisco IMA objects. This is an extension to the standard of ATM Forum IMA version 1.1, AF-PHY-0086.001 Spec. atmfImaMib. Acronyms and terms: ATM Asynchronous Transfer Mode CID Cell Identification (ICP CID) CRC Cyclic Redundancy Check DCB Data Compensation Buffer FE Far-End GSM Group State Machine HEC Header Error Check ICP IMA Control Protocol IDCR IMA Data Cell Rate IMA Inverse Multiplexing for ATM IMA ID IMA Group Identifier LID Link Identifier LIF Link Loss of IMA Frame defect LODS Link Out of Delay Synchronization defect LSI Link Stuff Indication M IMA frame size N Number of links configured in an IMA group NE Near-End OAM Operations And Maintenance SNMP Simple Network Management Protocol ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoImaGrpAlarmType(TextualConvention, Integer32):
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
        *(("cimaAlarmGroupStartupFe", 1),
          ("cimaAlarmGroupCfgAbort", 2),
          ("cimaAlarmGroupCfgAbortFe", 3),
          ("cimaAlarmGroupInsuffLinks", 4),
          ("cimaAlarmGroupInsuffLinksFe", 5),
          ("cimaAlarmGroupBlockedFe", 6),
          ("cimaAlarmGroupTimingSynch", 7))
    )

    if mibBuilder.loadTexts:
        description = "An identification of the event that causes the generation of a Cisco IMA group notification. The enums is a subset of enums from ImaAlarmType TEXTUAL-CONVENTION of IMA-MIB. CiscoImaGrpAlarmType is used specifically for IMA group alarms."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 12.2.3 on page 79"


class CiscoImaLinkAlarmType(TextualConvention, Integer32):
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("cimaAlarmLinkLif", 1),
          ("cimaAlarmLinkLods", 2),
          ("cimaAlarmLinkRfi", 3),
          ("cimaAlarmLinkTxMisConnect", 4),
          ("cimaAlarmLinkRxMisConnect", 5),
          ("cimaAlarmLinkTxFault", 6),
          ("cimaAlarmLinkRxFault", 7),
          ("cimaAlarmLinkTxUnusableFe", 8),
          ("cimaAlarmLinkRxUnusableFe", 9))
    )

    if mibBuilder.loadTexts:
        description = "An identification of the event that causes the generation of a Cisco IMA link notification. The enums is a subset of enums from ImaAlarmType TEXTUAL-CONVENTION of IMA-MIB. CiscoImaLinkAlarmType is used specifically for IMA link alarms."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 12.2.3 on page 79"


# MIB Managed Objects in the order of their OIDs

_CiscoImaMIBObjects_ObjectIdentity = ObjectIdentity
ciscoImaMIBObjects = _CiscoImaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1)
)
_CimaGrpAlarmType_Type = CiscoImaGrpAlarmType
_CimaGrpAlarmType_Object = MibScalar
cimaGrpAlarmType = _CimaGrpAlarmType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 1),
    _CimaGrpAlarmType_Type()
)
cimaGrpAlarmType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGrpAlarmType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cimaGrpAlarmType.setDescription("The notification object identifies the Cisco IMA group alarm.")
_CimaLinkAlarmType_Type = CiscoImaLinkAlarmType
_CimaLinkAlarmType_Object = MibScalar
cimaLinkAlarmType = _CimaLinkAlarmType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 2),
    _CimaLinkAlarmType_Type()
)
cimaLinkAlarmType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaLinkAlarmType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cimaLinkAlarmType.setDescription("The notification object identifies the Cisco IMA link alarm.")
_CimaGroupTable_Object = MibTable
cimaGroupTable = _CimaGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3)
)
if mibBuilder.loadTexts:
    cimaGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cimaGroupTable.setDescription("The Cisco IMA group table. This table contains Cisco extension objects for the imaGroupTable. Each entry in the table contains Cisco specific configuration, control, and status information for each IMA group.")
_CimaGroupEntry_Object = MibTableRow
cimaGroupEntry = _CimaGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cimaGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cimaGroupEntry.setDescription("An entry in the table containing additional management information applicable to a Cisco card/platform. When an entry is successfully created here, an entry in interfaces table is created with ifType value of atmIma(107), ifAdminStatus value of down(2), ifOperStatus value of down(2).")
_CimaGroupAccumulatedDelay_Type = MilliSeconds
_CimaGroupAccumulatedDelay_Object = MibTableColumn
cimaGroupAccumulatedDelay = _CimaGroupAccumulatedDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 1),
    _CimaGroupAccumulatedDelay_Type()
)
cimaGroupAccumulatedDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGroupAccumulatedDelay.setStatus("current")
if mibBuilder.loadTexts:
    cimaGroupAccumulatedDelay.setUnits("millisecond")
if mibBuilder.loadTexts:
    cimaGroupAccumulatedDelay.setDescription("This object indicates the amount of data per link that is accumulated in the DCBs of the IMA group. This is a result of deleting the slowest link of the IMA group.")


class _CimaGroupClearAccDelay_Type(TruthValue):
    """Custom type cimaGroupClearAccDelay based on TruthValue"""
    defaultValue = 2


_CimaGroupClearAccDelay_Type.__name__ = "TruthValue"
_CimaGroupClearAccDelay_Object = MibTableColumn
cimaGroupClearAccDelay = _CimaGroupClearAccDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 2),
    _CimaGroupClearAccDelay_Type()
)
cimaGroupClearAccDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaGroupClearAccDelay.setStatus("current")
if mibBuilder.loadTexts:
    cimaGroupClearAccDelay.setDescription("This object indicates whether or not to clear accumulated delays of the IMA group. When the delay is cleared, the group DCBs are cleared such that the current slowest link in the group does not have any data accumulated in its DCB. As a result of this action, the data is played out to the network faster than the port rate. The agent clears the IMA group accumulated delays when this object is set to value of true(1) from a manager. This is a control object which can be changed/modified when the imaGroupRowStatus is 'active'.")


class _CimaStuffAndCellIndication_Type(Bits):
    """Custom type cimaStuffAndCellIndication based on Bits"""
    namedValues = NamedValues(
        *(("lsibit0", 0),
          ("lsibit1", 1),
          ("lsibit2", 2))
    )

_CimaStuffAndCellIndication_Type.__name__ = "Bits"
_CimaStuffAndCellIndication_Object = MibTableColumn
cimaStuffAndCellIndication = _CimaStuffAndCellIndication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 3),
    _CimaStuffAndCellIndication_Type()
)
cimaStuffAndCellIndication.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaStuffAndCellIndication.setStatus("current")
if mibBuilder.loadTexts:
    cimaStuffAndCellIndication.setReference("ATM Forum IMA Spec v1.1, AF-PHY-0086.001, page 31.")
if mibBuilder.loadTexts:
    cimaStuffAndCellIndication.setDescription("This object specifies LSI bits 0-2. A combination of lsibit2, lsibit1, and lsibit0 indicates stuff event: -- 000 This is one out of the 2 ICP cells -- 001 Stuff event at the next PCP cell location -- 010 Stuff event in 2 ICP cell locations -- 011 Stuff event in 3 ICP cell locations -- 100 Stuff event in 4 ICP cell locations -- 111 No imminent stuff event that the Cisco specific card/platform supports.")


class _CimaGrpIntegrationUpTime_Type(MilliSeconds):
    """Custom type cimaGrpIntegrationUpTime based on MilliSeconds"""
    defaultValue = 10000

    subtypeSpec = MilliSeconds.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 400000),
    )


_CimaGrpIntegrationUpTime_Type.__name__ = "MilliSeconds"
_CimaGrpIntegrationUpTime_Object = MibTableColumn
cimaGrpIntegrationUpTime = _CimaGrpIntegrationUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 4),
    _CimaGrpIntegrationUpTime_Type()
)
cimaGrpIntegrationUpTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaGrpIntegrationUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpIntegrationUpTime.setUnits("millisecond")
if mibBuilder.loadTexts:
    cimaGrpIntegrationUpTime.setDescription("Integration time for the group UP status. The Group is declared to be UP if the status is UP persistently for the amount to time specified. The group changes to UP status immediately if 0 is specified.")


class _CimaGrpIntegrationDownTime_Type(MilliSeconds):
    """Custom type cimaGrpIntegrationDownTime based on MilliSeconds"""
    defaultValue = 2500

    subtypeSpec = MilliSeconds.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )


_CimaGrpIntegrationDownTime_Type.__name__ = "MilliSeconds"
_CimaGrpIntegrationDownTime_Object = MibTableColumn
cimaGrpIntegrationDownTime = _CimaGrpIntegrationDownTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 5),
    _CimaGrpIntegrationDownTime_Type()
)
cimaGrpIntegrationDownTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaGrpIntegrationDownTime.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpIntegrationDownTime.setUnits("millisecond")
if mibBuilder.loadTexts:
    cimaGrpIntegrationDownTime.setDescription("Integration time for the group DOWN status. The Group is declared to be DOWN if the status is DOWN persistently for the amount to time specified. The group changes to UP status immediately if 0 is specified.")
_CimaGrpNumTxIcpCells_Type = Counter32
_CimaGrpNumTxIcpCells_Object = MibTableColumn
cimaGrpNumTxIcpCells = _CimaGrpNumTxIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 6),
    _CimaGrpNumTxIcpCells_Type()
)
cimaGrpNumTxIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGrpNumTxIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpNumTxIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaGrpNumTxIcpCells.setDescription("Number of error-free transmitted ICP cells in the IMA group.")
_CimaGrpNumRxIcpCells_Type = Counter32
_CimaGrpNumRxIcpCells_Object = MibTableColumn
cimaGrpNumRxIcpCells = _CimaGrpNumRxIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 7),
    _CimaGrpNumRxIcpCells_Type()
)
cimaGrpNumRxIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGrpNumRxIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpNumRxIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaGrpNumRxIcpCells.setDescription("Number of error-free received ICP cells in the IMA group.")
_CimaGrpNumRxErrIcpCells_Type = Counter32
_CimaGrpNumRxErrIcpCells_Object = MibTableColumn
cimaGrpNumRxErrIcpCells = _CimaGrpNumRxErrIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 8),
    _CimaGrpNumRxErrIcpCells_Type()
)
cimaGrpNumRxErrIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGrpNumRxErrIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpNumRxErrIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaGrpNumRxErrIcpCells.setDescription("Number of Errored ICP Cells received on this IMA group. Errored ICP Cell is defined as: a cell with HEC or CRC error at an expected ICP cell position if it is not a missing cell.")
_CimaGrpNumRxInvalidIcpCells_Type = Counter32
_CimaGrpNumRxInvalidIcpCells_Object = MibTableColumn
cimaGrpNumRxInvalidIcpCells = _CimaGrpNumRxInvalidIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 9),
    _CimaGrpNumRxInvalidIcpCells_Type()
)
cimaGrpNumRxInvalidIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGrpNumRxInvalidIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpNumRxInvalidIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaGrpNumRxInvalidIcpCells.setDescription("Number of Invalid ICP Cells received on this IMA group. Invalid ICP Cell is defined as: Cell with good HEC & CRC and CID = ICP at expected frame position with (unexpected IMA OAM Label) or (unexpected LID) or (unexpected IMA ID) or (received M not equal to expected M of the IMA group) or (unexpected IMA frame number) or (unexpected ICP cell offset).")
_CimaGrpNumRxMissingIcpCells_Type = Counter32
_CimaGrpNumRxMissingIcpCells_Object = MibTableColumn
cimaGrpNumRxMissingIcpCells = _CimaGrpNumRxMissingIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 10),
    _CimaGrpNumRxMissingIcpCells_Type()
)
cimaGrpNumRxMissingIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGrpNumRxMissingIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpNumRxMissingIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaGrpNumRxMissingIcpCells.setDescription("Number of Missing ICP Cells at the expected ICP cell position on this IMA group.")
_CimaGrpNumTxMissingIcpCells_Type = Counter32
_CimaGrpNumTxMissingIcpCells_Object = MibTableColumn
cimaGrpNumTxMissingIcpCells = _CimaGrpNumTxMissingIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 11),
    _CimaGrpNumTxMissingIcpCells_Type()
)
cimaGrpNumTxMissingIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGrpNumTxMissingIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpNumTxMissingIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaGrpNumTxMissingIcpCells.setDescription("Number of ICP cells that could not be transmitted on this IMA group due to lack of resources, e.g. buffers.")


class _CimaGrpRestarting_Type(TruthValue):
    """Custom type cimaGrpRestarting based on TruthValue"""
    defaultValue = 2


_CimaGrpRestarting_Type.__name__ = "TruthValue"
_CimaGrpRestarting_Object = MibTableColumn
cimaGrpRestarting = _CimaGrpRestarting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 12),
    _CimaGrpRestarting_Type()
)
cimaGrpRestarting.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaGrpRestarting.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpRestarting.setDescription("The object controls if the IMA group restart is to be executed. During this operation the Group bringup procedure is restarted and the group will have to go through all the state transitions before it is declared Active. true(1) - restarting the IMA group false(2) - do not restart the IMA group The agent restarts the IMA group if it is set to value of true(1) request from a manager. When the agent is in the group restart transition state, it does not take any set to value of true(1) requests. The agent returns true(1) when it is in the process of group bringup. The agent returns false(2) after the completion of group restarting.")


class _CimaGrpNeVersion_Type(Integer32):
    """Custom type cimaGrpNeVersion based on Integer32"""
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
        *(("others", 1),
          ("version10", 2),
          ("version11", 3))
    )


_CimaGrpNeVersion_Type.__name__ = "Integer32"
_CimaGrpNeVersion_Object = MibTableColumn
cimaGrpNeVersion = _CimaGrpNeVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 13),
    _CimaGrpNeVersion_Type()
)
cimaGrpNeVersion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaGrpNeVersion.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpNeVersion.setReference("ATM Forum IMA v1.0 specification (af-phy-0086.000) and ATM Forum IMA v1.1 specification (af-phy-0086.001)")
if mibBuilder.loadTexts:
    cimaGrpNeVersion.setDescription("This object specifies IMA group version at the near end. others(1) no available version10(2) IMA 1.0 version11(3) IMA 1.1")
_CimaGrpMaxCellRate_Type = Gauge32
_CimaGrpMaxCellRate_Object = MibTableColumn
cimaGrpMaxCellRate = _CimaGrpMaxCellRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 14),
    _CimaGrpMaxCellRate_Type()
)
cimaGrpMaxCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGrpMaxCellRate.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpMaxCellRate.setUnits("cells per second")
if mibBuilder.loadTexts:
    cimaGrpMaxCellRate.setReference("ATM Forum IMA v1.1 specification (af-phy-0086.001), page 40.")
if mibBuilder.loadTexts:
    cimaGrpMaxCellRate.setDescription("This object indicates the IMA group's high water mark cell rate. The value is the same as the IDCR with all configured links in the 'active' state. It is derived according to the following equation: T1 based group = N * (3622 * (M-1)/M * 2048/2049) E1 based group = N * (4528 * (M-1)/M * 2048/2049) where M = IMA frame size N = Number of links configured in an IMA group.")


class _CimaGrpVerFallbackEnable_Type(TruthValue):
    """Custom type cimaGrpVerFallbackEnable based on TruthValue"""
    defaultValue = 1


_CimaGrpVerFallbackEnable_Type.__name__ = "TruthValue"
_CimaGrpVerFallbackEnable_Object = MibTableColumn
cimaGrpVerFallbackEnable = _CimaGrpVerFallbackEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 15),
    _CimaGrpVerFallbackEnable_Type()
)
cimaGrpVerFallbackEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaGrpVerFallbackEnable.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpVerFallbackEnable.setReference("ATM Forum IMA v1.1 specification (af-phy-0086.001), page 32.")
if mibBuilder.loadTexts:
    cimaGrpVerFallbackEnable.setDescription("This object controls the IMA version fallback support. Setting this object to true(1) will enable the fallback support. Setting this to false(2) will disable the fallback support.")


class _CimaGrpAutoRestartMode_Type(Integer32):
    """Custom type cimaGrpAutoRestartMode based on Integer32"""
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
        *(("disable", 1),
          ("relearn", 2),
          ("reuse", 3))
    )


_CimaGrpAutoRestartMode_Type.__name__ = "Integer32"
_CimaGrpAutoRestartMode_Object = MibTableColumn
cimaGrpAutoRestartMode = _CimaGrpAutoRestartMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 16),
    _CimaGrpAutoRestartMode_Type()
)
cimaGrpAutoRestartMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaGrpAutoRestartMode.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpAutoRestartMode.setDescription("This object specifies IMA unit sync up with FE behaviour. disable(1) auto-restart feature is disabled. relearn(2) In this mode, when IMA unit is restarted, the IMA unit ignores the expected IMA ID defined by cimaGrpRxImaIdExpected, and relearns the FE IMA ID. Relearning is a process that NE will try to sync up with any FE IMA IDs, when both NE and FE group transit to 'Operational' state for the first time, the agent will save this FE IMA ID to its persistent configuration. This learned FE IMA ID will be represented by cimaGrpRxImaIdExpected object. During relearning process, the agent returns value of '-1' for cimaGrpRxImaIdExpected object. reuse(3) In this mode, when IMA unit is restarted, the IMA unit will sync up with the expected FE group whose Id is specified by cimaGrpRxImaIdExpected. If the cimaGrpRxImaIdExpected object value is '-1', which indicates an undetermined FE IMA ID, the agent will relearn the FE IMA ID. The NE will use this FE IMA ID to sync up with FE in any subsequent card reset or IMA group restart.")


class _CimaGrpRxImaIdExpected_Type(Integer32):
    """Custom type cimaGrpRxImaIdExpected based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_CimaGrpRxImaIdExpected_Type.__name__ = "Integer32"
_CimaGrpRxImaIdExpected_Object = MibTableColumn
cimaGrpRxImaIdExpected = _CimaGrpRxImaIdExpected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 17),
    _CimaGrpRxImaIdExpected_Type()
)
cimaGrpRxImaIdExpected.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaGrpRxImaIdExpected.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpRxImaIdExpected.setReference("ATM Forum IMA v1.1 specification (af-phy-0086.001), page 31.")
if mibBuilder.loadTexts:
    cimaGrpRxImaIdExpected.setDescription("This object specifies the expected FE IMA ID or learned IMA ID. It is an extension to IMA-MIB's read-only object imaGroupRxImaId. The valid IMA ID range is from 0 to 255. The value '-1' of this object indicates an undetermined FE IMA ID. The following are the possible conditions for undetermined FE IMA ID in this object: [1] auto-restart feature is disabled. [2] in 'relearn' auto-restart mode, IMA group restarts and the relearning process is in progress. [3] in 'reuse' auto-restart mode, value of object cimaGrpRxImaIdExpected is set to '-1' and the relearning process is in progress.")


class _CimaGrpAutoRestartSyncState_Type(Integer32):
    """Custom type cimaGrpAutoRestartSyncState based on Integer32"""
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
        *(("disable", 1),
          ("inProgress", 2),
          ("loopbackSync", 3),
          ("tempSync", 4),
          ("feSync", 5))
    )


_CimaGrpAutoRestartSyncState_Type.__name__ = "Integer32"
_CimaGrpAutoRestartSyncState_Object = MibTableColumn
cimaGrpAutoRestartSyncState = _CimaGrpAutoRestartSyncState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 3, 1, 18),
    _CimaGrpAutoRestartSyncState_Type()
)
cimaGrpAutoRestartSyncState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaGrpAutoRestartSyncState.setStatus("current")
if mibBuilder.loadTexts:
    cimaGrpAutoRestartSyncState.setDescription("This object indicates the IMA group auto restart synchronization state. When the group auto-restart feature is enabled, the IMA unit runs in an enhanced IMA GSM mode. The object transits to one of following four states: disable auto-restart is disabled. inProgress auto-restart is enabled. The enhanced GSM is in this state when the group is added or restarted. loopbackSync IMA group has sync'd up to NE when all links in the group are in local loopback. tempSync IMA group has sync'd up to FE, but FE group Id is not the same as the expected FE group Id, but all ima links in the group are receiving the same IMA ID, but the IMA ID is not the same as the NE IMA ID. feSync a transition state when IMA group has sync'd up to FE group i.e., the FE IMA ID is the same as the expected IMA ID given by cimaGrpRxImaIdExpected. or the FE IMA ID is not the same as cimaGrpRxImaIdExpected, but the NE group is restarted with relearn option. or object cimaGrpRxImaIdExpected is value of '-1' and the NE group is restarted with reuse/relearn option. The agent always returns 'disable' if the auto-restart feature is disabled.")
_CimaLinkMappingTable_Object = MibTable
cimaLinkMappingTable = _CimaLinkMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 4)
)
if mibBuilder.loadTexts:
    cimaLinkMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkMappingTable.setDescription("The link mapping table is an IMA group oriented mapping table which associates an IMA group to its corresponding IMA links. It provides an efficient way of accessing to IMA links based on the knowledge of an IMA group. This is a read-only mapping table. The agent creates an entry when an IMA link identified by 'imaLinkIfIndex' is added to an IMA group identified by 'imaGroupIndex'. The agent removes an entry when an IMA link identified by 'imaLinkIfIndex' is removed from an IMA group identified by 'imaGroupIndex'. A state object 'cimaLinkState' provides the link state in either 'active' or 'nonactive'. The management station can query detailed information in imaGroupTable, and imaLinkTable with the two index readily available.")
_CimaLinkMappingEntry_Object = MibTableRow
cimaLinkMappingEntry = _CimaLinkMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 4, 1)
)
cimaLinkMappingEntry.setIndexNames(
    (0, "IMA-MIB", "imaGroupIndex"),
    (0, "IMA-MIB", "imaLinkIfIndex"),
)
if mibBuilder.loadTexts:
    cimaLinkMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkMappingEntry.setDescription("An entry in the table containing an IMA group oriented mapping from 'imaGroupIndex' to 'imaLinkIfIndex'.")


class _CimaLinkState_Type(Integer32):
    """Custom type cimaLinkState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("nonactive", 2))
    )


_CimaLinkState_Type.__name__ = "Integer32"
_CimaLinkState_Object = MibTableColumn
cimaLinkState = _CimaLinkState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 4, 1, 1),
    _CimaLinkState_Type()
)
cimaLinkState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaLinkState.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkState.setDescription("This object indicates whether the IMA link is in active(1) state or nonactive(2) state.")
_CimaLinkTable_Object = MibTable
cimaLinkTable = _CimaLinkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5)
)
if mibBuilder.loadTexts:
    cimaLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkTable.setDescription("The Cisco IMA link table. This table has Cisco specific configuration, and status management information for IMA links.")
_CimaLinkEntry_Object = MibTableRow
cimaLinkEntry = _CimaLinkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cimaLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkEntry.setDescription("An entry in the table, containing status and configuration information of an IMA link.")


class _CimaLinkLifIntUpTime_Type(MilliSeconds):
    """Custom type cimaLinkLifIntUpTime based on MilliSeconds"""
    defaultValue = 2500

    subtypeSpec = MilliSeconds.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 25000),
    )


_CimaLinkLifIntUpTime_Type.__name__ = "MilliSeconds"
_CimaLinkLifIntUpTime_Object = MibTableColumn
cimaLinkLifIntUpTime = _CimaLinkLifIntUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 1),
    _CimaLinkLifIntUpTime_Type()
)
cimaLinkLifIntUpTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaLinkLifIntUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkLifIntUpTime.setUnits("millisecond")
if mibBuilder.loadTexts:
    cimaLinkLifIntUpTime.setDescription("IMA LIF integration up time. The agent declares LIF alarm immediately if 0 is specified.")


class _CimaLinkLifIntDownTime_Type(MilliSeconds):
    """Custom type cimaLinkLifIntDownTime based on MilliSeconds"""
    defaultValue = 10000

    subtypeSpec = MilliSeconds.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 25000),
    )


_CimaLinkLifIntDownTime_Type.__name__ = "MilliSeconds"
_CimaLinkLifIntDownTime_Object = MibTableColumn
cimaLinkLifIntDownTime = _CimaLinkLifIntDownTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 2),
    _CimaLinkLifIntDownTime_Type()
)
cimaLinkLifIntDownTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaLinkLifIntDownTime.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkLifIntDownTime.setUnits("millisecond")
if mibBuilder.loadTexts:
    cimaLinkLifIntDownTime.setDescription("IMA LIF integration down time. The agent undeclares LIF alarm immediately if 0 is specified.")


class _CimaLinkLodsIntUpTime_Type(MilliSeconds):
    """Custom type cimaLinkLodsIntUpTime based on MilliSeconds"""
    defaultValue = 2500

    subtypeSpec = MilliSeconds.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 25000),
    )


_CimaLinkLodsIntUpTime_Type.__name__ = "MilliSeconds"
_CimaLinkLodsIntUpTime_Object = MibTableColumn
cimaLinkLodsIntUpTime = _CimaLinkLodsIntUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 3),
    _CimaLinkLodsIntUpTime_Type()
)
cimaLinkLodsIntUpTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaLinkLodsIntUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkLodsIntUpTime.setUnits("millisecond")
if mibBuilder.loadTexts:
    cimaLinkLodsIntUpTime.setDescription("IMA LODS integration up time. The agent declares LODS alarm immediately if 0 is specified.")


class _CimaLinkLodsIntDownTime_Type(MilliSeconds):
    """Custom type cimaLinkLodsIntDownTime based on MilliSeconds"""
    defaultValue = 10000

    subtypeSpec = MilliSeconds.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 25000),
    )


_CimaLinkLodsIntDownTime_Type.__name__ = "MilliSeconds"
_CimaLinkLodsIntDownTime_Object = MibTableColumn
cimaLinkLodsIntDownTime = _CimaLinkLodsIntDownTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 4),
    _CimaLinkLodsIntDownTime_Type()
)
cimaLinkLodsIntDownTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cimaLinkLodsIntDownTime.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkLodsIntDownTime.setUnits("millisecond")
if mibBuilder.loadTexts:
    cimaLinkLodsIntDownTime.setDescription("IMA LODS integration down time. The agent undeclares IMA LODS alarm immediately if 0 is specified.")
_CimaLinkNumTxIcpCells_Type = Counter32
_CimaLinkNumTxIcpCells_Object = MibTableColumn
cimaLinkNumTxIcpCells = _CimaLinkNumTxIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 5),
    _CimaLinkNumTxIcpCells_Type()
)
cimaLinkNumTxIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaLinkNumTxIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkNumTxIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaLinkNumTxIcpCells.setDescription("Number of error-free transmitted ICP cells on this link of the IMA group.")
_CimaLinkNumRxIcpCells_Type = Counter32
_CimaLinkNumRxIcpCells_Object = MibTableColumn
cimaLinkNumRxIcpCells = _CimaLinkNumRxIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 6),
    _CimaLinkNumRxIcpCells_Type()
)
cimaLinkNumRxIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaLinkNumRxIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkNumRxIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaLinkNumRxIcpCells.setDescription("Number of error-free received ICP cells on this link of the IMA group.")
_CimaLinkNumRxErrIcpCells_Type = Counter32
_CimaLinkNumRxErrIcpCells_Object = MibTableColumn
cimaLinkNumRxErrIcpCells = _CimaLinkNumRxErrIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 7),
    _CimaLinkNumRxErrIcpCells_Type()
)
cimaLinkNumRxErrIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaLinkNumRxErrIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkNumRxErrIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaLinkNumRxErrIcpCells.setDescription("Number of Errored ICP Cell received on this link of the IMA group. Errored ICP Cell is defined as: a cell with HEC or CRC error at an expected ICP cell position if it is not a missing cell.")
_CimaLinkNumRxInvalidIcpCells_Type = Counter32
_CimaLinkNumRxInvalidIcpCells_Object = MibTableColumn
cimaLinkNumRxInvalidIcpCells = _CimaLinkNumRxInvalidIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 8),
    _CimaLinkNumRxInvalidIcpCells_Type()
)
cimaLinkNumRxInvalidIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaLinkNumRxInvalidIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkNumRxInvalidIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaLinkNumRxInvalidIcpCells.setDescription("Number of Invalid ICP Cell received on this link of the IMA group. Invalid ICP Cell is defined as: Cell with good HEC & CRC and CID = ICP at expected frame position with (unexpected IMA OAM Label) or (unexpected LID) or (unexpected IMA ID) or (received M not equal to expected M of the IMA group) or (unexpected IMA frame number) or (unexpected ICP cell offset).")
_CimaLinkNumRxMissingIcpCells_Type = Counter32
_CimaLinkNumRxMissingIcpCells_Object = MibTableColumn
cimaLinkNumRxMissingIcpCells = _CimaLinkNumRxMissingIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 9),
    _CimaLinkNumRxMissingIcpCells_Type()
)
cimaLinkNumRxMissingIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaLinkNumRxMissingIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkNumRxMissingIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaLinkNumRxMissingIcpCells.setDescription("Number of Missing ICP Cell at the expected ICP cell position on this link of the IMA group")
_CimaLinkNumTxMissingIcpCells_Type = Counter32
_CimaLinkNumTxMissingIcpCells_Object = MibTableColumn
cimaLinkNumTxMissingIcpCells = _CimaLinkNumTxMissingIcpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 5, 1, 10),
    _CimaLinkNumTxMissingIcpCells_Type()
)
cimaLinkNumTxMissingIcpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaLinkNumTxMissingIcpCells.setStatus("current")
if mibBuilder.loadTexts:
    cimaLinkNumTxMissingIcpCells.setUnits("cells")
if mibBuilder.loadTexts:
    cimaLinkNumTxMissingIcpCells.setDescription("Number of ICP cells that could not be transmitted on this link of the IMA group due to lack of resources (buffers).")
_CimaFeatureTable_Object = MibTable
cimaFeatureTable = _CimaFeatureTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 6)
)
if mibBuilder.loadTexts:
    cimaFeatureTable.setStatus("current")
if mibBuilder.loadTexts:
    cimaFeatureTable.setDescription("The Cisco IMA feature table. This table provides IMA features supported in a Cisco card. Any SNMP set to the writable object has card wide impact on all IMA groups and IMA links.")
_CimaFeatureEntry_Object = MibTableRow
cimaFeatureEntry = _CimaFeatureEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 6, 1)
)
cimaFeatureEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cimaFeatureEntry.setStatus("current")
if mibBuilder.loadTexts:
    cimaFeatureEntry.setDescription("An entry in the table containing IMA features supported and additional information applicable to a physical entity with class 'module(9)'.")


class _CimaMaxImaGroupsSupported_Type(Unsigned32):
    """Custom type cimaMaxImaGroupsSupported based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CimaMaxImaGroupsSupported_Type.__name__ = "Unsigned32"
_CimaMaxImaGroupsSupported_Object = MibTableColumn
cimaMaxImaGroupsSupported = _CimaMaxImaGroupsSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 6, 1, 1),
    _CimaMaxImaGroupsSupported_Type()
)
cimaMaxImaGroupsSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaMaxImaGroupsSupported.setStatus("current")
if mibBuilder.loadTexts:
    cimaMaxImaGroupsSupported.setDescription("This object represents the maximum number of IMA Groups supported.")


class _CimaConfiguredImaGroups_Type(Gauge32):
    """Custom type cimaConfiguredImaGroups based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CimaConfiguredImaGroups_Type.__name__ = "Gauge32"
_CimaConfiguredImaGroups_Object = MibTableColumn
cimaConfiguredImaGroups = _CimaConfiguredImaGroups_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 6, 1, 2),
    _CimaConfiguredImaGroups_Type()
)
cimaConfiguredImaGroups.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimaConfiguredImaGroups.setStatus("current")
if mibBuilder.loadTexts:
    cimaConfiguredImaGroups.setDescription("This object represents the current number of IMA Groups configured.")


class _CimaMinGrpTxImaId_Type(Unsigned32):
    """Custom type cimaMinGrpTxImaId based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CimaMinGrpTxImaId_Type.__name__ = "Unsigned32"
_CimaMinGrpTxImaId_Object = MibTableColumn
cimaMinGrpTxImaId = _CimaMinGrpTxImaId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 6, 1, 3),
    _CimaMinGrpTxImaId_Type()
)
cimaMinGrpTxImaId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimaMinGrpTxImaId.setStatus("current")
if mibBuilder.loadTexts:
    cimaMinGrpTxImaId.setDescription("This object specifies the minimum value of the IMA ID range supported.")


class _CimaMaxGrpTxImaId_Type(Unsigned32):
    """Custom type cimaMaxGrpTxImaId based on Unsigned32"""
    defaultValue = 255

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CimaMaxGrpTxImaId_Type.__name__ = "Unsigned32"
_CimaMaxGrpTxImaId_Object = MibTableColumn
cimaMaxGrpTxImaId = _CimaMaxGrpTxImaId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 6, 1, 4),
    _CimaMaxGrpTxImaId_Type()
)
cimaMaxGrpTxImaId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimaMaxGrpTxImaId.setStatus("current")
if mibBuilder.loadTexts:
    cimaMaxGrpTxImaId.setDescription("This object specifies the maximum value of the IMA ID range supported.")


class _CimaVerFallbackEnable_Type(TruthValue):
    """Custom type cimaVerFallbackEnable based on TruthValue"""
    defaultValue = 1


_CimaVerFallbackEnable_Type.__name__ = "TruthValue"
_CimaVerFallbackEnable_Object = MibTableColumn
cimaVerFallbackEnable = _CimaVerFallbackEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 6, 1, 5),
    _CimaVerFallbackEnable_Type()
)
cimaVerFallbackEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimaVerFallbackEnable.setStatus("current")
if mibBuilder.loadTexts:
    cimaVerFallbackEnable.setReference("ATM Forum IMA v1.1 specification (af-phy-0086.001), page 32.")
if mibBuilder.loadTexts:
    cimaVerFallbackEnable.setDescription("This object controls the IMA version fallback support. Setting this object to true(1) will enable the fallback support. Setting this to false(2) will disable the fallback support. Any set to this object has an impact on all the IMA groups configured.")


class _CimaAutoRestartEnable_Type(TruthValue):
    """Custom type cimaAutoRestartEnable based on TruthValue"""
    defaultValue = 2


_CimaAutoRestartEnable_Type.__name__ = "TruthValue"
_CimaAutoRestartEnable_Object = MibTableColumn
cimaAutoRestartEnable = _CimaAutoRestartEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 1, 6, 1, 6),
    _CimaAutoRestartEnable_Type()
)
cimaAutoRestartEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimaAutoRestartEnable.setStatus("current")
if mibBuilder.loadTexts:
    cimaAutoRestartEnable.setReference("ATM Forum IMA v1.0 spec. (af-phy-0086.000), page 53-57 or ATM Forum IMA v1.1 spec. (af-phy-0086.001), page 55-59.")
if mibBuilder.loadTexts:
    cimaAutoRestartEnable.setDescription("This object specifies IMA unit restart behaviour. By default, the IMA unit runs in the standard GSM mode. If the object is set to 'true', the IMA unit will be in auto restart mode running with an enhanced IMA GSM. The usage of loopbacks is an essential part of maintenance, and it is required that the FE IMA ID is always administratively kept different from the NE IMA ID. Any set to this object has an impact on all the IMA group configured.")
_CiscoImaMIBConformance_ObjectIdentity = ObjectIdentity
ciscoImaMIBConformance = _CiscoImaMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2)
)
_CiscoImaMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoImaMIBCompliances = _CiscoImaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 1)
)
_CiscoImaMIBGroups_ObjectIdentity = ObjectIdentity
ciscoImaMIBGroups = _CiscoImaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 2)
)
imaGroupEntry.registerAugmentions(
    ("CISCO-IMA-MIB",
     "cimaGroupEntry")
)
cimaGroupEntry.setIndexNames(*imaGroupEntry.getIndexNames())
imaLinkEntry.registerAugmentions(
    ("CISCO-IMA-MIB",
     "cimaLinkEntry")
)
cimaLinkEntry.setIndexNames(*imaLinkEntry.getIndexNames())

# Managed Objects groups

ciscoImaGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 2, 1)
)
ciscoImaGroupGroup.setObjects(
      *(("CISCO-IMA-MIB", "cimaGroupAccumulatedDelay"),
        ("CISCO-IMA-MIB", "cimaGroupClearAccDelay"),
        ("CISCO-IMA-MIB", "cimaStuffAndCellIndication"),
        ("CISCO-IMA-MIB", "cimaGrpIntegrationUpTime"),
        ("CISCO-IMA-MIB", "cimaGrpIntegrationDownTime"),
        ("CISCO-IMA-MIB", "cimaGrpNumTxIcpCells"),
        ("CISCO-IMA-MIB", "cimaGrpNumRxIcpCells"),
        ("CISCO-IMA-MIB", "cimaGrpNumRxErrIcpCells"),
        ("CISCO-IMA-MIB", "cimaGrpNumRxInvalidIcpCells"),
        ("CISCO-IMA-MIB", "cimaGrpNumRxMissingIcpCells"),
        ("CISCO-IMA-MIB", "cimaGrpNumTxMissingIcpCells"),
        ("CISCO-IMA-MIB", "cimaGrpRestarting"),
        ("CISCO-IMA-MIB", "cimaGrpNeVersion"),
        ("CISCO-IMA-MIB", "cimaGrpMaxCellRate"))
)
if mibBuilder.loadTexts:
    ciscoImaGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImaGroupGroup.setDescription("A set of objects providing configuration and status information for a Cisco IMA extension group definition.")

ciscoImaLinkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 2, 2)
)
ciscoImaLinkGroup.setObjects(
      *(("CISCO-IMA-MIB", "cimaLinkLifIntUpTime"),
        ("CISCO-IMA-MIB", "cimaLinkLodsIntUpTime"),
        ("CISCO-IMA-MIB", "cimaLinkLifIntDownTime"),
        ("CISCO-IMA-MIB", "cimaLinkLodsIntDownTime"),
        ("CISCO-IMA-MIB", "cimaLinkNumTxIcpCells"),
        ("CISCO-IMA-MIB", "cimaLinkNumRxIcpCells"),
        ("CISCO-IMA-MIB", "cimaLinkNumRxErrIcpCells"),
        ("CISCO-IMA-MIB", "cimaLinkNumRxInvalidIcpCells"),
        ("CISCO-IMA-MIB", "cimaLinkNumRxMissingIcpCells"),
        ("CISCO-IMA-MIB", "cimaLinkNumTxMissingIcpCells"))
)
if mibBuilder.loadTexts:
    ciscoImaLinkGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImaLinkGroup.setDescription("A set of objects providing status information for a Cisco IMA extension link.")

ciscoImaLinkMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 2, 3)
)
ciscoImaLinkMappingGroup.setObjects(
    ("CISCO-IMA-MIB", "cimaLinkState")
)
if mibBuilder.loadTexts:
    ciscoImaLinkMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImaLinkMappingGroup.setDescription("A set of objects providing IMA group to IMA link lookup and IMA link state.")

ciscoImaAlarmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 2, 4)
)
ciscoImaAlarmGroup.setObjects(
      *(("CISCO-IMA-MIB", "cimaGrpAlarmType"),
        ("CISCO-IMA-MIB", "cimaLinkAlarmType"))
)
if mibBuilder.loadTexts:
    ciscoImaAlarmGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoImaAlarmGroup.setDescription("A set of objects used in the notification of Cisco IMA group and link alarms.")

ciscoImaFeatureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 2, 5)
)
ciscoImaFeatureGroup.setObjects(
      *(("CISCO-IMA-MIB", "cimaMaxImaGroupsSupported"),
        ("CISCO-IMA-MIB", "cimaConfiguredImaGroups"),
        ("CISCO-IMA-MIB", "cimaMinGrpTxImaId"),
        ("CISCO-IMA-MIB", "cimaMaxGrpTxImaId"),
        ("CISCO-IMA-MIB", "cimaVerFallbackEnable"),
        ("CISCO-IMA-MIB", "cimaAutoRestartEnable"))
)
if mibBuilder.loadTexts:
    ciscoImaFeatureGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImaFeatureGroup.setDescription("A set of objects providing IMA feature information and configurations.")

ciscoImaAutoRestartGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 2, 6)
)
ciscoImaAutoRestartGroup.setObjects(
      *(("CISCO-IMA-MIB", "cimaGrpAutoRestartMode"),
        ("CISCO-IMA-MIB", "cimaGrpRxImaIdExpected"),
        ("CISCO-IMA-MIB", "cimaGrpAutoRestartSyncState"))
)
if mibBuilder.loadTexts:
    ciscoImaAutoRestartGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImaAutoRestartGroup.setDescription("A set of objects providing IMA group auto-restart feature configuration and status information.")

ciscoImaVerFallbackSupportGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 2, 7)
)
ciscoImaVerFallbackSupportGroup.setObjects(
    ("CISCO-IMA-MIB", "cimaGrpVerFallbackEnable")
)
if mibBuilder.loadTexts:
    ciscoImaVerFallbackSupportGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoImaVerFallbackSupportGroup.setDescription("A set of objects providing IMA group version fallback control support.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoImaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 1, 1)
)
ciscoImaMIBCompliance.setObjects(
      *(("CISCO-IMA-MIB", "ciscoImaGroupGroup"),
        ("CISCO-IMA-MIB", "ciscoImaLinkGroup"))
)
if mibBuilder.loadTexts:
    ciscoImaMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoImaMIBCompliance.setDescription("The Compliance statement for Cisco ATM IMA management group.")

ciscoImaMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 235, 2, 1, 2)
)
ciscoImaMIBCompliance1.setObjects(
      *(("CISCO-IMA-MIB", "ciscoImaGroupGroup"),
        ("CISCO-IMA-MIB", "ciscoImaLinkGroup"),
        ("CISCO-IMA-MIB", "ciscoImaLinkMappingGroup"),
        ("CISCO-IMA-MIB", "ciscoImaFeatureGroup"),
        ("CISCO-IMA-MIB", "ciscoImaAutoRestartGroup"),
        ("CISCO-IMA-MIB", "ciscoImaVerFallbackSupportGroup"))
)
if mibBuilder.loadTexts:
    ciscoImaMIBCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImaMIBCompliance1.setDescription("The Compliance statement for Cisco ATM IMA management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IMA-MIB",
    **{"CiscoImaGrpAlarmType": CiscoImaGrpAlarmType,
       "CiscoImaLinkAlarmType": CiscoImaLinkAlarmType,
       "ciscoImaMIB": ciscoImaMIB,
       "ciscoImaMIBObjects": ciscoImaMIBObjects,
       "cimaGrpAlarmType": cimaGrpAlarmType,
       "cimaLinkAlarmType": cimaLinkAlarmType,
       "cimaGroupTable": cimaGroupTable,
       "cimaGroupEntry": cimaGroupEntry,
       "cimaGroupAccumulatedDelay": cimaGroupAccumulatedDelay,
       "cimaGroupClearAccDelay": cimaGroupClearAccDelay,
       "cimaStuffAndCellIndication": cimaStuffAndCellIndication,
       "cimaGrpIntegrationUpTime": cimaGrpIntegrationUpTime,
       "cimaGrpIntegrationDownTime": cimaGrpIntegrationDownTime,
       "cimaGrpNumTxIcpCells": cimaGrpNumTxIcpCells,
       "cimaGrpNumRxIcpCells": cimaGrpNumRxIcpCells,
       "cimaGrpNumRxErrIcpCells": cimaGrpNumRxErrIcpCells,
       "cimaGrpNumRxInvalidIcpCells": cimaGrpNumRxInvalidIcpCells,
       "cimaGrpNumRxMissingIcpCells": cimaGrpNumRxMissingIcpCells,
       "cimaGrpNumTxMissingIcpCells": cimaGrpNumTxMissingIcpCells,
       "cimaGrpRestarting": cimaGrpRestarting,
       "cimaGrpNeVersion": cimaGrpNeVersion,
       "cimaGrpMaxCellRate": cimaGrpMaxCellRate,
       "cimaGrpVerFallbackEnable": cimaGrpVerFallbackEnable,
       "cimaGrpAutoRestartMode": cimaGrpAutoRestartMode,
       "cimaGrpRxImaIdExpected": cimaGrpRxImaIdExpected,
       "cimaGrpAutoRestartSyncState": cimaGrpAutoRestartSyncState,
       "cimaLinkMappingTable": cimaLinkMappingTable,
       "cimaLinkMappingEntry": cimaLinkMappingEntry,
       "cimaLinkState": cimaLinkState,
       "cimaLinkTable": cimaLinkTable,
       "cimaLinkEntry": cimaLinkEntry,
       "cimaLinkLifIntUpTime": cimaLinkLifIntUpTime,
       "cimaLinkLifIntDownTime": cimaLinkLifIntDownTime,
       "cimaLinkLodsIntUpTime": cimaLinkLodsIntUpTime,
       "cimaLinkLodsIntDownTime": cimaLinkLodsIntDownTime,
       "cimaLinkNumTxIcpCells": cimaLinkNumTxIcpCells,
       "cimaLinkNumRxIcpCells": cimaLinkNumRxIcpCells,
       "cimaLinkNumRxErrIcpCells": cimaLinkNumRxErrIcpCells,
       "cimaLinkNumRxInvalidIcpCells": cimaLinkNumRxInvalidIcpCells,
       "cimaLinkNumRxMissingIcpCells": cimaLinkNumRxMissingIcpCells,
       "cimaLinkNumTxMissingIcpCells": cimaLinkNumTxMissingIcpCells,
       "cimaFeatureTable": cimaFeatureTable,
       "cimaFeatureEntry": cimaFeatureEntry,
       "cimaMaxImaGroupsSupported": cimaMaxImaGroupsSupported,
       "cimaConfiguredImaGroups": cimaConfiguredImaGroups,
       "cimaMinGrpTxImaId": cimaMinGrpTxImaId,
       "cimaMaxGrpTxImaId": cimaMaxGrpTxImaId,
       "cimaVerFallbackEnable": cimaVerFallbackEnable,
       "cimaAutoRestartEnable": cimaAutoRestartEnable,
       "ciscoImaMIBConformance": ciscoImaMIBConformance,
       "ciscoImaMIBCompliances": ciscoImaMIBCompliances,
       "ciscoImaMIBCompliance": ciscoImaMIBCompliance,
       "ciscoImaMIBCompliance1": ciscoImaMIBCompliance1,
       "ciscoImaMIBGroups": ciscoImaMIBGroups,
       "ciscoImaGroupGroup": ciscoImaGroupGroup,
       "ciscoImaLinkGroup": ciscoImaLinkGroup,
       "ciscoImaLinkMappingGroup": ciscoImaLinkMappingGroup,
       "ciscoImaAlarmGroup": ciscoImaAlarmGroup,
       "ciscoImaFeatureGroup": ciscoImaFeatureGroup,
       "ciscoImaAutoRestartGroup": ciscoImaAutoRestartGroup,
       "ciscoImaVerFallbackSupportGroup": ciscoImaVerFallbackSupportGroup}
)
