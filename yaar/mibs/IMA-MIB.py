# SNMP MIB module (IMA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IMA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:39 2026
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

(InterfaceIndex,
 InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero",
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
 enterprises,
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
    "enterprises",
    "iso")

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

atmfImaMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1)
)
if mibBuilder.loadTexts:
    atmfImaMib.setRevisions(
        ("1999-02-11 18:30",
         "1997-01-09 22:45")
    )
if mibBuilder.loadTexts:
    atmfImaMib.setLastUpdated("9902111830Z")
if mibBuilder.loadTexts:
    atmfImaMib.setOrganization("The ATM Forum")
if mibBuilder.loadTexts:
    atmfImaMib.setContactInfo("ATM Forum World Headquarters 2570 West El Camino Real Suite 304 Mountain View, CA 94040-1313 USA Phone: +1 415 949 6700 Fax: +1 415 949 6705 email: info@atmforum.com")
if mibBuilder.loadTexts:
    atmfImaMib.setDescription("The MIB module for managing ATM Forum Inverse Multiplexing for ATM (IMA) interfaces.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MilliSeconds(TextualConvention, Integer32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Time in milliseconds"


class ImaGroupState(TextualConvention, Integer32):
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("notConfigured", 1),
          ("startUp", 2),
          ("startUpAck", 3),
          ("configAbortUnsupportedM", 4),
          ("configAbortIncompatibleSymmetry", 5),
          ("configAbortOther", 6),
          ("insufficientLinks", 7),
          ("blocked", 8),
          ("operational", 9),
          ("configAbortUnsupportedImaVersion", 10))
    )

    if mibBuilder.loadTexts:
        description = "State of the IMA group."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 10.2.1 on page 55"


class ImaGroupFailureStatus(TextualConvention, Integer32):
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
              14)
        )
    )
    namedValues = NamedValues(
        *(("noFailure", 1),
          ("startUpNe", 2),
          ("startUpFe", 3),
          ("invalidMValueNe", 4),
          ("invalidMValueFe", 5),
          ("failedAssymetricNe", 6),
          ("failedAssymetricFe", 7),
          ("insufficientLinksNe", 8),
          ("insufficientLinksFe", 9),
          ("blockedNe", 10),
          ("blockedFe", 11),
          ("otherFailure", 12),
          ("invalidImaVersionNe", 13),
          ("invalidImaVersionFe", 14))
    )

    if mibBuilder.loadTexts:
        description = "Failure reason of an IMA group."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 10.2.1, page 55"


class ImaAlarmStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cleared", 1),
          ("declared", 2))
    )

    if mibBuilder.loadTexts:
        description = "A qualification of the IMA trap which indicates if the condition causing the trap has been detected (declared) or is no longer present (cleared)."


class ImaAlarmType(TextualConvention, Integer32):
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
              16)
        )
    )
    namedValues = NamedValues(
        *(("imaAlarmLinkLif", 1),
          ("imaAlarmLinkLods", 2),
          ("imaAlarmLinkRfi", 3),
          ("imaAlarmLinkTxMisConnect", 4),
          ("imaAlarmLinkRxMisConnect", 5),
          ("imaAlarmLinkTxFault", 6),
          ("imaAlarmLinkRxFault", 7),
          ("imaAlarmLinkTxUnusableFe", 8),
          ("imaAlarmLinkRxUnusableFe", 9),
          ("imaAlarmGroupStartupFe", 10),
          ("imaAlarmGroupCfgAbort", 11),
          ("imaAlarmGroupCfgAbortFe", 12),
          ("imaAlarmGroupInsuffLinks", 13),
          ("imaAlarmGroupInsuffLinksFe", 14),
          ("imaAlarmGroupBlockedFe", 15),
          ("imaAlarmGroupTimingSynch", 16))
    )

    if mibBuilder.loadTexts:
        description = "An identification of the event that caused the generation of the IMA trap."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 12.2.3 on page 79"


class ImaGroupTxClkMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ctc", 1),
          ("itc", 2))
    )

    if mibBuilder.loadTexts:
        description = "Indicate the transmit clock mode of the IMA group. There are two possible modes: the Common Transmit Clock (CTC) and the Independent Transmit Clock (ITC). The CTC mode corresponds to the case when the transmit clock of all IMA links are derived from the same source. The ITC configuration corresponds to the case where there is at least one IMA link whose transmit clock is derived from a source different than at least another link transmit clock."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 7 on page 38"


class ImaGroupSymmetry(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("symmetricOperation", 1),
          ("asymmetricOperation", 2),
          ("asymmetricConfiguration", 3))
    )

    if mibBuilder.loadTexts:
        description = "The group symmetry mode adjusted during the group start-up."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 5.2.2.7 on page 35"


class ImaFrameLength(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(32,
              64,
              128,
              256)
        )
    )
    namedValues = NamedValues(
        *(("m32", 32),
          ("m64", 64),
          ("m128", 128),
          ("m256", 256))
    )

    if mibBuilder.loadTexts:
        description = "Length of the IMA frames."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 5.2.2.4.2 on page 34"


class ImaLinkState(TextualConvention, Integer32):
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("notInGroup", 1),
          ("unusableNoGivenReason", 2),
          ("unusableFault", 3),
          ("unusableMisconnected", 4),
          ("unusableInhibited", 5),
          ("unusableFailed", 6),
          ("usable", 7),
          ("active", 8))
    )

    if mibBuilder.loadTexts:
        description = "State of a link belonging to an IMA group."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 10.1.2 on page 48"


class ImaLinkFailureStatus(TextualConvention, Integer32):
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
        *(("noFailure", 1),
          ("imaLinkFailure", 2),
          ("lifFailure", 3),
          ("lodsFailure", 4),
          ("misConnected", 5),
          ("blocked", 6),
          ("fault", 7),
          ("farEndTxLinkUnusable", 8),
          ("farEndRxLinkUnusable", 9))
    )

    if mibBuilder.loadTexts:
        description = "Local failure status of a link belonging to an IMA group."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 10.1.2 on page 48"


class ImaTestProcStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("operating", 2),
          ("linkFail", 3))
    )

    if mibBuilder.loadTexts:
        description = "States of the Test Pattern Procedure."
    if mibBuilder.loadTexts:
        reference = "ATM Forum IMA v1.1, Section 13 on page 81"


# MIB Managed Objects in the order of their OIDs

_AtmForum_ObjectIdentity = ObjectIdentity
atmForum = _AtmForum_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353)
)
_AtmForumNetworkManagement_ObjectIdentity = ObjectIdentity
atmForumNetworkManagement = _AtmForumNetworkManagement_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5)
)
_AtmfIma_ObjectIdentity = ObjectIdentity
atmfIma = _AtmfIma_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 7)
)
_AtmfImaMibObjects_ObjectIdentity = ObjectIdentity
atmfImaMibObjects = _AtmfImaMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1)
)


class _ImaGroupNumber_Type(Integer32):
    """Custom type imaGroupNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_ImaGroupNumber_Type.__name__ = "Integer32"
_ImaGroupNumber_Object = MibScalar
imaGroupNumber = _ImaGroupNumber_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 1),
    _ImaGroupNumber_Type()
)
imaGroupNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupNumber.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupNumber.setDescription("The number of IMA groups configured on this system.")
_ImaGroupTable_Object = MibTable
imaGroupTable = _ImaGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2)
)
if mibBuilder.loadTexts:
    imaGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTable.setDescription("The IMA Group Configuration table.")
_ImaGroupEntry_Object = MibTableRow
imaGroupEntry = _ImaGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1)
)
imaGroupEntry.setIndexNames(
    (0, "IMA-MIB", "imaGroupIndex"),
)
if mibBuilder.loadTexts:
    imaGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupEntry.setDescription("An entry in the IMA Group table.")


class _ImaGroupIndex_Type(Integer32):
    """Custom type imaGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_ImaGroupIndex_Type.__name__ = "Integer32"
_ImaGroupIndex_Object = MibTableColumn
imaGroupIndex = _ImaGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 1),
    _ImaGroupIndex_Type()
)
imaGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    imaGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupIndex.setDescription("A unique value for the IMA Group.")
_ImaGroupRowStatus_Type = RowStatus
_ImaGroupRowStatus_Object = MibTableColumn
imaGroupRowStatus = _ImaGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 2),
    _ImaGroupRowStatus_Type()
)
imaGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupRowStatus.setDescription("The imaGroupRowStatus object allows create, change, and delete operations on imaGroupTable entries. To create a new conceptual row (or instance) of the imaGroupTable, imaGroupRowStatus must be set to 'createAndWait' or 'createAndGo'. If settable, a successful set of the following objects must be performed before the imaGroupRowStatus of a new conceptual row can be set to 'active': imaGroupMinNumTxLinks imaGroupMinNumRxLinks imaGroupTxImaId Some objects in the imaGroupTable control settings which can only be established or changed at group start-up time. These objects include: imaGroupTxImaId imaGroupSymmetry imaGroupTxFrameLength To change (modify) the imaGroupTxImaId object, the manager must first set imaGroupRowStatus to 'notInService'. However, changes to the following two objects can be optionally allowed while the imaGroupRowStatus is 'active': imaGroupSymmetry imaGroupTxFrameLength These two objects can be changed when the imaGroupRowStatus is 'active' in order to allow the far-end to recover from its Config-Aborted state without having to force the near-end Group State machine to go to the 'Not Configured' state. Changing these object values after group start-up has completed causes a restart of the IMA group. Alternatively, as noted above, the agent implementation may simply require the imaGroupRowStatus object to first be set to 'notInService' before allowing changes to either of these two objects. To remove (delete) an imaGroupTable entry from this table, set imaGroupRowStatus to 'destroy'. Setting the imaGroupRowStatus to 'active' has the effect of activating the Group Startup Procedure. The Group Startup Procedure uses provisioned links that have imaLinkRowStatus set to 'active' and imaLinkGroupIndex set to the imaGroupIndex in this conceptual row. When the imaGroupRowStatus is not in 'active' state, the Group State machine is in its 'Not Configured' state.")
_ImaGroupIfIndex_Type = InterfaceIndex
_ImaGroupIfIndex_Object = MibTableColumn
imaGroupIfIndex = _ImaGroupIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 3),
    _ImaGroupIfIndex_Type()
)
imaGroupIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupIfIndex.setDescription("This object identifies the logical interface number ('ifIndex') assigned to this IMA group, and is used to identify corresponding rows in the Interfaces MIB. Note that re-initialization of the management agent may cause a client's 'imaGroupIfIndex' to change.")
_ImaGroupNeState_Type = ImaGroupState
_ImaGroupNeState_Object = MibTableColumn
imaGroupNeState = _ImaGroupNeState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 4),
    _ImaGroupNeState_Type()
)
imaGroupNeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupNeState.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupNeState.setReference("ATM Forum IMA v1.1, Section 10.2.1 on page 55")
if mibBuilder.loadTexts:
    imaGroupNeState.setDescription("The current operational state of the near-end IMA Group State Machine.")
_ImaGroupFeState_Type = ImaGroupState
_ImaGroupFeState_Object = MibTableColumn
imaGroupFeState = _ImaGroupFeState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 5),
    _ImaGroupFeState_Type()
)
imaGroupFeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupFeState.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupFeState.setReference("ATM Forum IMA v1.1, Section 10.2.1 on page 55")
if mibBuilder.loadTexts:
    imaGroupFeState.setDescription("The current operational state of the far-end IMA Group State Machine.")
_ImaGroupFailureStatus_Type = ImaGroupFailureStatus
_ImaGroupFailureStatus_Object = MibTableColumn
imaGroupFailureStatus = _ImaGroupFailureStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 6),
    _ImaGroupFailureStatus_Type()
)
imaGroupFailureStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupFailureStatus.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupFailureStatus.setReference("ATM Forum IMA v1.1, Section 10.2.1 on page 55")
if mibBuilder.loadTexts:
    imaGroupFailureStatus.setDescription("The current failure status of the IMA group (the reason why the GTSM is in the down state).")


class _ImaGroupSymmetry_Type(ImaGroupSymmetry):
    """Custom type imaGroupSymmetry based on ImaGroupSymmetry"""
    defaultValue = 1


_ImaGroupSymmetry_Type.__name__ = "ImaGroupSymmetry"
_ImaGroupSymmetry_Object = MibTableColumn
imaGroupSymmetry = _ImaGroupSymmetry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 7),
    _ImaGroupSymmetry_Type()
)
imaGroupSymmetry.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupSymmetry.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupSymmetry.setReference("ATM Forum IMA v1.1, Section 5.2.2.7 on page 35")
if mibBuilder.loadTexts:
    imaGroupSymmetry.setDescription("Symmetry of the IMA group.")


class _ImaGroupMinNumTxLinks_Type(Integer32):
    """Custom type imaGroupMinNumTxLinks based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_ImaGroupMinNumTxLinks_Type.__name__ = "Integer32"
_ImaGroupMinNumTxLinks_Object = MibTableColumn
imaGroupMinNumTxLinks = _ImaGroupMinNumTxLinks_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 8),
    _ImaGroupMinNumTxLinks_Type()
)
imaGroupMinNumTxLinks.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupMinNumTxLinks.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupMinNumTxLinks.setReference("ATM Forum IMA v1.1, Section 10.2.1.1 on page 55")
if mibBuilder.loadTexts:
    imaGroupMinNumTxLinks.setDescription("Minimum number of transmit links required to be Active for the IMA group to be in the Operational state.")


class _ImaGroupMinNumRxLinks_Type(Integer32):
    """Custom type imaGroupMinNumRxLinks based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_ImaGroupMinNumRxLinks_Type.__name__ = "Integer32"
_ImaGroupMinNumRxLinks_Object = MibTableColumn
imaGroupMinNumRxLinks = _ImaGroupMinNumRxLinks_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 9),
    _ImaGroupMinNumRxLinks_Type()
)
imaGroupMinNumRxLinks.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupMinNumRxLinks.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupMinNumRxLinks.setReference("ATM Forum IMA v1.1, Section 10.2.1.1 on page 55")
if mibBuilder.loadTexts:
    imaGroupMinNumRxLinks.setDescription("Minimum number of receive links required to be Active for the IMA group to be in the Operational state.")


class _ImaGroupNeTxClkMode_Type(ImaGroupTxClkMode):
    """Custom type imaGroupNeTxClkMode based on ImaGroupTxClkMode"""
    defaultValue = 1


_ImaGroupNeTxClkMode_Type.__name__ = "ImaGroupTxClkMode"
_ImaGroupNeTxClkMode_Object = MibTableColumn
imaGroupNeTxClkMode = _ImaGroupNeTxClkMode_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 10),
    _ImaGroupNeTxClkMode_Type()
)
imaGroupNeTxClkMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupNeTxClkMode.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupNeTxClkMode.setReference("ATM Forum IMA v1.1, Section 7 on page 38")
if mibBuilder.loadTexts:
    imaGroupNeTxClkMode.setDescription("Transmit clocking mode used by the near-end IMA group.")
_ImaGroupFeTxClkMode_Type = ImaGroupTxClkMode
_ImaGroupFeTxClkMode_Object = MibTableColumn
imaGroupFeTxClkMode = _ImaGroupFeTxClkMode_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 11),
    _ImaGroupFeTxClkMode_Type()
)
imaGroupFeTxClkMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupFeTxClkMode.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupFeTxClkMode.setReference("ATM Forum IMA v1.1, Section 7 on page 38")
if mibBuilder.loadTexts:
    imaGroupFeTxClkMode.setDescription("Transmit clocking mode used by the far-end IMA group.")
_ImaGroupTxTimingRefLink_Type = InterfaceIndexOrZero
_ImaGroupTxTimingRefLink_Object = MibTableColumn
imaGroupTxTimingRefLink = _ImaGroupTxTimingRefLink_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 12),
    _ImaGroupTxTimingRefLink_Type()
)
imaGroupTxTimingRefLink.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupTxTimingRefLink.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTxTimingRefLink.setReference("ATM Forum IMA v1.1, Section 8.1.1 on page 41")
if mibBuilder.loadTexts:
    imaGroupTxTimingRefLink.setDescription("The ifIndex of the transmit timing reference link to be used by the near-end for IMA data cell clock recovery from the ATM layer. The distinguished value of zero may be used if no link has been configured in the IMA group, or if the transmit timing reference link has not yet been selected.")
_ImaGroupRxTimingRefLink_Type = InterfaceIndexOrZero
_ImaGroupRxTimingRefLink_Object = MibTableColumn
imaGroupRxTimingRefLink = _ImaGroupRxTimingRefLink_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 13),
    _ImaGroupRxTimingRefLink_Type()
)
imaGroupRxTimingRefLink.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupRxTimingRefLink.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupRxTimingRefLink.setReference("ATM Forum IMA v1.1, Section 8.1.1 on page 41")
if mibBuilder.loadTexts:
    imaGroupRxTimingRefLink.setDescription("The ifIndex of the receive timing reference link to be used by near-end for IMA data cell clock recovery toward the ATM layer. The distinguished value of zero may be used if no link has been configured in the IMA group, or if the receive timing reference link has not yet been detected.")
_ImaGroupLastChange_Type = DateAndTime
_ImaGroupLastChange_Object = MibTableColumn
imaGroupLastChange = _ImaGroupLastChange_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 14),
    _ImaGroupLastChange_Type()
)
imaGroupLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupLastChange.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupLastChange.setDescription("The time-of-day the IMA group last changed operational state (i.e., value of imaGroupNeState changed).")


class _ImaGroupTxImaId_Type(Integer32):
    """Custom type imaGroupTxImaId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_ImaGroupTxImaId_Type.__name__ = "Integer32"
_ImaGroupTxImaId_Object = MibTableColumn
imaGroupTxImaId = _ImaGroupTxImaId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 15),
    _ImaGroupTxImaId_Type()
)
imaGroupTxImaId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupTxImaId.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTxImaId.setReference("ATM Forum IMA v1.1, Section 5.2.2.6 on page 35")
if mibBuilder.loadTexts:
    imaGroupTxImaId.setDescription("The IMA ID currently in use by the near-end IMA function.")


class _ImaGroupRxImaId_Type(Integer32):
    """Custom type imaGroupRxImaId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_ImaGroupRxImaId_Type.__name__ = "Integer32"
_ImaGroupRxImaId_Object = MibTableColumn
imaGroupRxImaId = _ImaGroupRxImaId_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 16),
    _ImaGroupRxImaId_Type()
)
imaGroupRxImaId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupRxImaId.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupRxImaId.setReference("ATM Forum IMA v1.1, Section 5.2.2.6 on page 35")
if mibBuilder.loadTexts:
    imaGroupRxImaId.setDescription("The IMA ID currently in use by the far-end IMA function.")


class _ImaGroupTxFrameLength_Type(ImaFrameLength):
    """Custom type imaGroupTxFrameLength based on ImaFrameLength"""
    defaultValue = 128


_ImaGroupTxFrameLength_Type.__name__ = "ImaFrameLength"
_ImaGroupTxFrameLength_Object = MibTableColumn
imaGroupTxFrameLength = _ImaGroupTxFrameLength_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 17),
    _ImaGroupTxFrameLength_Type()
)
imaGroupTxFrameLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupTxFrameLength.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTxFrameLength.setReference("ATM Forum IMA v1.1, Section 5.2.2.4.2 on page 34")
if mibBuilder.loadTexts:
    imaGroupTxFrameLength.setDescription("The frame length to be used by the IMA group in the transmit direction. Can only be set when the IMA group is startup.")
_ImaGroupRxFrameLength_Type = ImaFrameLength
_ImaGroupRxFrameLength_Object = MibTableColumn
imaGroupRxFrameLength = _ImaGroupRxFrameLength_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 18),
    _ImaGroupRxFrameLength_Type()
)
imaGroupRxFrameLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupRxFrameLength.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupRxFrameLength.setReference("ATM Forum IMA v1.1, Section 5.2.2.4.2 on page 34")
if mibBuilder.loadTexts:
    imaGroupRxFrameLength.setDescription("Value of IMA frame length as received from remote IMA function.")


class _ImaGroupDiffDelayMax_Type(MilliSeconds):
    """Custom type imaGroupDiffDelayMax based on MilliSeconds"""
    defaultValue = 25


_ImaGroupDiffDelayMax_Type.__name__ = "MilliSeconds"
_ImaGroupDiffDelayMax_Object = MibTableColumn
imaGroupDiffDelayMax = _ImaGroupDiffDelayMax_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 19),
    _ImaGroupDiffDelayMax_Type()
)
imaGroupDiffDelayMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupDiffDelayMax.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupDiffDelayMax.setReference("ATM Forum IMA v1.1, Section 9.2 on page 45")
if mibBuilder.loadTexts:
    imaGroupDiffDelayMax.setDescription("The maximum number of milliseconds of differential delay among the links that will be tolerated on this interface.")
_ImaGroupLeastDelayLink_Type = InterfaceIndexOrZero
_ImaGroupLeastDelayLink_Object = MibTableColumn
imaGroupLeastDelayLink = _ImaGroupLeastDelayLink_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 20),
    _ImaGroupLeastDelayLink_Type()
)
imaGroupLeastDelayLink.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupLeastDelayLink.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupLeastDelayLink.setReference("ATM Forum IMA v1.1, Section 9.2 on page 45")
if mibBuilder.loadTexts:
    imaGroupLeastDelayLink.setDescription("The ifIndex of the link configured in the IMA group which has the smallest link propagation delay. The distinguished value of zero may be used if no link has been configured in the IMA group, or if the link with the smallest link propagation delay has not yet been determined.")
_ImaGroupDiffDelayMaxObs_Type = MilliSeconds
_ImaGroupDiffDelayMaxObs_Object = MibTableColumn
imaGroupDiffDelayMaxObs = _ImaGroupDiffDelayMaxObs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 21),
    _ImaGroupDiffDelayMaxObs_Type()
)
imaGroupDiffDelayMaxObs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupDiffDelayMaxObs.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupDiffDelayMaxObs.setReference("ATM Forum IMA v1.1, Section 9.2 on page 45")
if mibBuilder.loadTexts:
    imaGroupDiffDelayMaxObs.setDescription("The latest maximum differential delay observed (in milliseconds) between the links having the least and most link propagation delay, among the receive links that are currently configured in the IMA group.")


class _ImaGroupAlphaValue_Type(Integer32):
    """Custom type imaGroupAlphaValue based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2),
    )


_ImaGroupAlphaValue_Type.__name__ = "Integer32"
_ImaGroupAlphaValue_Object = MibTableColumn
imaGroupAlphaValue = _ImaGroupAlphaValue_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 22),
    _ImaGroupAlphaValue_Type()
)
imaGroupAlphaValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupAlphaValue.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupAlphaValue.setReference("ATM Forum IMA v1.1, Section 11 on page 68")
if mibBuilder.loadTexts:
    imaGroupAlphaValue.setDescription("This indicates the 'alpha' value used to specify the number of consecutive invalid ICP cells to be detected before moving to the IMA Hunt state from the IMA Sync state.")


class _ImaGroupBetaValue_Type(Integer32):
    """Custom type imaGroupBetaValue based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5),
    )


_ImaGroupBetaValue_Type.__name__ = "Integer32"
_ImaGroupBetaValue_Object = MibTableColumn
imaGroupBetaValue = _ImaGroupBetaValue_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 23),
    _ImaGroupBetaValue_Type()
)
imaGroupBetaValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupBetaValue.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupBetaValue.setReference("ATM Forum IMA v1.1, Section 11 on page 68")
if mibBuilder.loadTexts:
    imaGroupBetaValue.setDescription("This indicates the 'beta' value used to specify the number of consecutive errored ICP cells to be detected before moving to the IMA Hunt state from the IMA Sync state.")


class _ImaGroupGammaValue_Type(Integer32):
    """Custom type imaGroupGammaValue based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5),
    )


_ImaGroupGammaValue_Type.__name__ = "Integer32"
_ImaGroupGammaValue_Object = MibTableColumn
imaGroupGammaValue = _ImaGroupGammaValue_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 24),
    _ImaGroupGammaValue_Type()
)
imaGroupGammaValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupGammaValue.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupGammaValue.setReference("ATM Forum IMA v1.1, Section 11 on page 68")
if mibBuilder.loadTexts:
    imaGroupGammaValue.setDescription("This indicates the 'gamma' value used to specify the number of consecutive valid ICP cells to be detected before moving to the IMA Sync state from the IMA PreSync state.")
_ImaGroupRunningSecs_Type = Gauge32
_ImaGroupRunningSecs_Object = MibTableColumn
imaGroupRunningSecs = _ImaGroupRunningSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 25),
    _ImaGroupRunningSecs_Type()
)
imaGroupRunningSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupRunningSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupRunningSecs.setReference("ATM Forum IMA v1.1, Section 10.2.1 on page 55")
if mibBuilder.loadTexts:
    imaGroupRunningSecs.setDescription("The amount of time (in seconds) since this IMA group has been in the Operational state.")
_ImaGroupUnavailSecs_Type = Counter32
_ImaGroupUnavailSecs_Object = MibTableColumn
imaGroupUnavailSecs = _ImaGroupUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 26),
    _ImaGroupUnavailSecs_Type()
)
imaGroupUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupUnavailSecs.setReference("ATM Forum IMA v1.1, Section 10.2.1 on page 55 and (R-136) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupUnavailSecs.setDescription("Count of one second intervals where the IMA Group Traffic State Machine is Down.")
_ImaGroupNeNumFailures_Type = Counter32
_ImaGroupNeNumFailures_Object = MibTableColumn
imaGroupNeNumFailures = _ImaGroupNeNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 27),
    _ImaGroupNeNumFailures_Type()
)
imaGroupNeNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupNeNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupNeNumFailures.setReference("ATM Forum IMA v1.1, (R-137) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupNeNumFailures.setDescription("The number of times a near-end group failure (Config-Aborted, Insufficient-Links) has been reported since power-up or reboot.")
_ImaGroupFeNumFailures_Type = Counter32
_ImaGroupFeNumFailures_Object = MibTableColumn
imaGroupFeNumFailures = _ImaGroupFeNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 28),
    _ImaGroupFeNumFailures_Type()
)
imaGroupFeNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupFeNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupFeNumFailures.setReference("ATM Forum IMA v1.1, (O-25) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupFeNumFailures.setDescription("The number of times a far-end group failure (Config-Aborted-FE, Insufficient-Links-FE, Blocked-FE) has been reported since power-up or reboot. This is an optional attribute.")
_ImaGroupTxAvailCellRate_Type = Gauge32
_ImaGroupTxAvailCellRate_Object = MibTableColumn
imaGroupTxAvailCellRate = _ImaGroupTxAvailCellRate_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 29),
    _ImaGroupTxAvailCellRate_Type()
)
imaGroupTxAvailCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupTxAvailCellRate.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTxAvailCellRate.setDescription("The current cell rate (truncated value in cells per second) provided by this IMA group in the transmit direction, considering all the transmit links in the Active state.")
_ImaGroupRxAvailCellRate_Type = Gauge32
_ImaGroupRxAvailCellRate_Object = MibTableColumn
imaGroupRxAvailCellRate = _ImaGroupRxAvailCellRate_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 30),
    _ImaGroupRxAvailCellRate_Type()
)
imaGroupRxAvailCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupRxAvailCellRate.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupRxAvailCellRate.setDescription("The current cell rate (truncated value in cells per second) provided by this IMA group in the receive direction, considering all the receive links in the Active state.")
_ImaGroupNumTxCfgLinks_Type = Gauge32
_ImaGroupNumTxCfgLinks_Object = MibTableColumn
imaGroupNumTxCfgLinks = _ImaGroupNumTxCfgLinks_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 31),
    _ImaGroupNumTxCfgLinks_Type()
)
imaGroupNumTxCfgLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupNumTxCfgLinks.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupNumTxCfgLinks.setDescription("The number of links that are configured to transmit in this IMA group. This attribute overwrites the value of the imaGroupNumRxActLinks attribute when the IMA group is configured in the Symmetrical Configuration group symmetry mode.")
_ImaGroupNumRxCfgLinks_Type = Gauge32
_ImaGroupNumRxCfgLinks_Object = MibTableColumn
imaGroupNumRxCfgLinks = _ImaGroupNumRxCfgLinks_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 32),
    _ImaGroupNumRxCfgLinks_Type()
)
imaGroupNumRxCfgLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupNumRxCfgLinks.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupNumRxCfgLinks.setDescription("The number of links that are configured to receive in this IMA group. This attribute is overwritten by the value of the imaGroupNumTxActLinks attribute when the IMA group is configured in the Symmetrical Configuration group symmetry mode.")
_ImaGroupNumTxActLinks_Type = Gauge32
_ImaGroupNumTxActLinks_Object = MibTableColumn
imaGroupNumTxActLinks = _ImaGroupNumTxActLinks_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 33),
    _ImaGroupNumTxActLinks_Type()
)
imaGroupNumTxActLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupNumTxActLinks.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupNumTxActLinks.setDescription("The number of links which are configured to transmit and are currently Active in this IMA group.")
_ImaGroupNumRxActLinks_Type = Gauge32
_ImaGroupNumRxActLinks_Object = MibTableColumn
imaGroupNumRxActLinks = _ImaGroupNumRxActLinks_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 34),
    _ImaGroupNumRxActLinks_Type()
)
imaGroupNumRxActLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupNumRxActLinks.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupNumRxActLinks.setDescription("The number of links which are configured to receive and are currently Active in this IMA group.")


class _ImaGroupTestLinkIfIndex_Type(InterfaceIndexOrZero):
    """Custom type imaGroupTestLinkIfIndex based on InterfaceIndexOrZero"""
    defaultValue = 0


_ImaGroupTestLinkIfIndex_Type.__name__ = "InterfaceIndexOrZero"
_ImaGroupTestLinkIfIndex_Object = MibTableColumn
imaGroupTestLinkIfIndex = _ImaGroupTestLinkIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 35),
    _ImaGroupTestLinkIfIndex_Type()
)
imaGroupTestLinkIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupTestLinkIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTestLinkIfIndex.setReference("ATM Forum IMA v1.1, Section 13 on page 81")
if mibBuilder.loadTexts:
    imaGroupTestLinkIfIndex.setDescription("This object is used to designate an interface as the test link for use in the Test Pattern Procedure. The distinguished value of zero specifies that the implementation may choose the Test Link, in which case, the implementation may also choose the value of 'imaGroupTestPattern'. The value zero may also be used if no link has yet been added to the group. Note that this value is NOT the same as the Tx LID value, but instead either identifies the ifIndex value of the test link to be used by the Test Pattern Procedure (i.e., the link whose LID value is inserted in the Tx LID field of the transmitted ICP cells), or identifies that the implementation may choose the test link (if the value is zero).")


class _ImaGroupTestPattern_Type(Integer32):
    """Custom type imaGroupTestPattern based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_ImaGroupTestPattern_Type.__name__ = "Integer32"
_ImaGroupTestPattern_Object = MibTableColumn
imaGroupTestPattern = _ImaGroupTestPattern_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 36),
    _ImaGroupTestPattern_Type()
)
imaGroupTestPattern.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupTestPattern.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTestPattern.setReference("ATM Forum IMA v1.1, Section 13 on page 81")
if mibBuilder.loadTexts:
    imaGroupTestPattern.setDescription("The value of this object is used to specify the Tx Test Pattern in an IMA group loopback operation. A value in the range 0 to 255 designates a specific pattern. The distinguished value of -1 specifies that the implementation may choose the value. In this case, the implementation may also choose the value of 'imaGroupTestLinkIfIndex'. It is recommended that the specific value 255 not be used for testing, since by (R-137) the IMA interface is required to transmit 0xFF (i.e., 255) when the incoming test command is inactive or the test link is not detected, and thus it cannot be established for certain whether 255 was received due to an actual loopback operation or due to the normal operation of an IMA that is not performing (or else cannot perform) the test pattern procedure.")


class _ImaGroupTestProcStatus_Type(ImaTestProcStatus):
    """Custom type imaGroupTestProcStatus based on ImaTestProcStatus"""
    defaultValue = 1


_ImaGroupTestProcStatus_Type.__name__ = "ImaTestProcStatus"
_ImaGroupTestProcStatus_Object = MibTableColumn
imaGroupTestProcStatus = _ImaGroupTestProcStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 37),
    _ImaGroupTestProcStatus_Type()
)
imaGroupTestProcStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaGroupTestProcStatus.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTestProcStatus.setReference("ATM Forum IMA v1.1, Section 13 on page 81")
if mibBuilder.loadTexts:
    imaGroupTestProcStatus.setDescription("This object is used to enable or disable the Test Pattern Procedure, and to note whether at least one link failed the test. The test is started by setting operating(2) status. If any link should fail the test, the IMA will set the status to linkFail(3). The linkFail(3) state will persist until either the disabled(1) state is set or until no instance of imaLinkTestProcStatus has the value linkFail(3). Only the values disabled(1) and operating(2) may be written. Writing the operating(2) value will not cause clearing of the linkFail(3) state.")


class _ImaGroupValidIntervals_Type(Integer32):
    """Custom type imaGroupValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_ImaGroupValidIntervals_Type.__name__ = "Integer32"
_ImaGroupValidIntervals_Object = MibTableColumn
imaGroupValidIntervals = _ImaGroupValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 38),
    _ImaGroupValidIntervals_Type()
)
imaGroupValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupValidIntervals.setReference("ATM Forum IMA v1.1, (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupValidIntervals.setDescription("The number of previous 15 minute intervals for which valid data was collected. The value will be 96 unless the IMA group table entry was created within the last 24 hours, in which case the value will be the number of complete 15 minute intervals since the IMA group table entry was created. In the case where the agent is a proxy, it is possible that some intervals are unavailable. In this case, this value is the maximum interval number for which valid data is available. This attribute is only mandatory when the IMA Group Interval Statistics and/or IMA Group Total Statistics objects are implemented.")


class _ImaGroupInvalidIntervals_Type(Integer32):
    """Custom type imaGroupInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_ImaGroupInvalidIntervals_Type.__name__ = "Integer32"
_ImaGroupInvalidIntervals_Object = MibTableColumn
imaGroupInvalidIntervals = _ImaGroupInvalidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 39),
    _ImaGroupInvalidIntervals_Type()
)
imaGroupInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupInvalidIntervals.setReference("ATM Forum IMA v1.1, (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupInvalidIntervals.setDescription("The number of intervals for which no valid data is available. This attribute is only mandatory when the IMA Group Interval Statistics and/or IMA Group Total Statistics objects are implemented.")


class _ImaGroupTimeElapsed_Type(Integer32):
    """Custom type imaGroupTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_ImaGroupTimeElapsed_Type.__name__ = "Integer32"
_ImaGroupTimeElapsed_Object = MibTableColumn
imaGroupTimeElapsed = _ImaGroupTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 40),
    _ImaGroupTimeElapsed_Type()
)
imaGroupTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTimeElapsed.setReference("ATM Forum IMA v1.1, (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupTimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the current measurement period. This attribute is only mandatory when the IMA Group Current Statistics are implemented.")


class _ImaGroupTxOamLabelValue_Type(Integer32):
    """Custom type imaGroupTxOamLabelValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_ImaGroupTxOamLabelValue_Type.__name__ = "Integer32"
_ImaGroupTxOamLabelValue_Object = MibTableColumn
imaGroupTxOamLabelValue = _ImaGroupTxOamLabelValue_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 41),
    _ImaGroupTxOamLabelValue_Type()
)
imaGroupTxOamLabelValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupTxOamLabelValue.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTxOamLabelValue.setReference("ATM Forum IMA v1.1, Section 5.2.2.3 on page 32")
if mibBuilder.loadTexts:
    imaGroupTxOamLabelValue.setDescription("IMA OAM Label value transmitted by the NE IMA unit.")


class _ImaGroupRxOamLabelValue_Type(Integer32):
    """Custom type imaGroupRxOamLabelValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_ImaGroupRxOamLabelValue_Type.__name__ = "Integer32"
_ImaGroupRxOamLabelValue_Object = MibTableColumn
imaGroupRxOamLabelValue = _ImaGroupRxOamLabelValue_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 2, 1, 42),
    _ImaGroupRxOamLabelValue_Type()
)
imaGroupRxOamLabelValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupRxOamLabelValue.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupRxOamLabelValue.setReference("ATM Forum IMA v1.1, Section 5.2.2.3 on page 32")
if mibBuilder.loadTexts:
    imaGroupRxOamLabelValue.setDescription("IMA OAM Label value transmitted by the FE IMA unit. The value 0 likely means that the IMA unit has not received an OAM Label from the FE IMA unit at this time.")
_ImaGroupMappingTable_Object = MibTable
imaGroupMappingTable = _ImaGroupMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 3)
)
if mibBuilder.loadTexts:
    imaGroupMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupMappingTable.setDescription("A table mapping the 'ifIndex' values of 'imaGroupIfIndex' to the 'imaGroupIndex' values of the corresponding IMA group.")
_ImaGroupMappingEntry_Object = MibTableRow
imaGroupMappingEntry = _ImaGroupMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 3, 1)
)
imaGroupMappingEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    imaGroupMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupMappingEntry.setDescription("Each row describes one ifIndex to imaGroupIndex mapping.")
_ImaGroupMappingIndex_Type = Integer32
_ImaGroupMappingIndex_Object = MibTableColumn
imaGroupMappingIndex = _ImaGroupMappingIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 3, 1, 1),
    _ImaGroupMappingIndex_Type()
)
imaGroupMappingIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupMappingIndex.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupMappingIndex.setDescription("The imaGroupIndex of the IMA Group which implements the specified interface.")
_ImaLinkTable_Object = MibTable
imaLinkTable = _ImaLinkTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4)
)
if mibBuilder.loadTexts:
    imaLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTable.setDescription("The IMA group Link Status and Configuration table.")
_ImaLinkEntry_Object = MibTableRow
imaLinkEntry = _ImaLinkEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1)
)
imaLinkEntry.setIndexNames(
    (0, "IMA-MIB", "imaLinkIfIndex"),
)
if mibBuilder.loadTexts:
    imaLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkEntry.setDescription("An entry in the IMA Group Link table.")
_ImaLinkIfIndex_Type = InterfaceIndex
_ImaLinkIfIndex_Object = MibTableColumn
imaLinkIfIndex = _ImaLinkIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 1),
    _ImaLinkIfIndex_Type()
)
imaLinkIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    imaLinkIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIfIndex.setDescription("This corresponds to the 'ifIndex' of the MIB-II interface on which this link is established. This object also corresponds to the logical number ('ifIndex') assigned to this IMA link.")
_ImaLinkRowStatus_Type = RowStatus
_ImaLinkRowStatus_Object = MibTableColumn
imaLinkRowStatus = _ImaLinkRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 2),
    _ImaLinkRowStatus_Type()
)
imaLinkRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaLinkRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkRowStatus.setDescription("The imaLinkRowStatus object allows create, change, and delete operations on imaLinkTable entries. To create a new conceptual row (or instance) of the imaLinkTable, imaLinkRowStatus must be set to 'createAndWait' or 'createAndGo'. A successful set of the imaLinkGroupIndex object must be performed before the imaLinkRowStatus of a new conceptual row can be set to 'active'. To change (modify) the imaLinkGroupIndex in an imaLinkTable entry, the imaLinkRowStatus object must first be set to 'notInService'. Only then can this object in the conceptual row be modified. This is due to the fact that the imaLinkGroupIndex object provides the association between a physical IMA link and the IMA group to which it belongs, and setting the imaLinkGroupIndex object to a different value has the effect of changing the association between a physical IMA link and an IMA group. To place the link 'in group', the imaLinkRowStatus object is set to 'active'. While the row is not in 'active' state, both the Transmit and Receive IMA link state machines are in the 'Not In Group' state. To remove (delete) an imaLinkTable entry from this table, set this object to 'destroy'.")
_ImaLinkGroupIndex_Type = Integer32
_ImaLinkGroupIndex_Object = MibTableColumn
imaLinkGroupIndex = _ImaLinkGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 3),
    _ImaLinkGroupIndex_Type()
)
imaLinkGroupIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    imaLinkGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkGroupIndex.setDescription("The value which identifies the IMA group (imaGroupIndex) of which this link is a member.")
_ImaLinkNeTxState_Type = ImaLinkState
_ImaLinkNeTxState_Object = MibTableColumn
imaLinkNeTxState = _ImaLinkNeTxState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 4),
    _ImaLinkNeTxState_Type()
)
imaLinkNeTxState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkNeTxState.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkNeTxState.setReference("ATM Forum IMA v1.1, Section 10.1.2 on page 48")
if mibBuilder.loadTexts:
    imaLinkNeTxState.setDescription("The current state of the near-end transmit link.")
_ImaLinkNeRxState_Type = ImaLinkState
_ImaLinkNeRxState_Object = MibTableColumn
imaLinkNeRxState = _ImaLinkNeRxState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 5),
    _ImaLinkNeRxState_Type()
)
imaLinkNeRxState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkNeRxState.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkNeRxState.setReference("ATM Forum IMA v1.1, Section 10.1.2 on page 48")
if mibBuilder.loadTexts:
    imaLinkNeRxState.setDescription("The current state of the near-end receive link.")
_ImaLinkFeTxState_Type = ImaLinkState
_ImaLinkFeTxState_Object = MibTableColumn
imaLinkFeTxState = _ImaLinkFeTxState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 6),
    _ImaLinkFeTxState_Type()
)
imaLinkFeTxState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkFeTxState.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkFeTxState.setReference("ATM Forum IMA v1.1, Section 10.1.2 on page 48")
if mibBuilder.loadTexts:
    imaLinkFeTxState.setDescription("The current state of the far-end transmit link as reported via ICP cells.")
_ImaLinkFeRxState_Type = ImaLinkState
_ImaLinkFeRxState_Object = MibTableColumn
imaLinkFeRxState = _ImaLinkFeRxState_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 7),
    _ImaLinkFeRxState_Type()
)
imaLinkFeRxState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkFeRxState.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkFeRxState.setReference("ATM Forum IMA v1.1, Section 10.1.2 on page 48")
if mibBuilder.loadTexts:
    imaLinkFeRxState.setDescription("The current state of the far-end receive link as reported via ICP cells.")
_ImaLinkNeRxFailureStatus_Type = ImaLinkFailureStatus
_ImaLinkNeRxFailureStatus_Object = MibTableColumn
imaLinkNeRxFailureStatus = _ImaLinkNeRxFailureStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 8),
    _ImaLinkNeRxFailureStatus_Type()
)
imaLinkNeRxFailureStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkNeRxFailureStatus.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkNeRxFailureStatus.setReference("ATM Forum IMA v1.1, Section 10.1.2 on page 48")
if mibBuilder.loadTexts:
    imaLinkNeRxFailureStatus.setDescription("The current link failure status of the near-end receive link.")
_ImaLinkFeRxFailureStatus_Type = ImaLinkFailureStatus
_ImaLinkFeRxFailureStatus_Object = MibTableColumn
imaLinkFeRxFailureStatus = _ImaLinkFeRxFailureStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 9),
    _ImaLinkFeRxFailureStatus_Type()
)
imaLinkFeRxFailureStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkFeRxFailureStatus.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkFeRxFailureStatus.setReference("ATM Forum IMA v1.1, Section 10.1.2 on page 48")
if mibBuilder.loadTexts:
    imaLinkFeRxFailureStatus.setDescription("The current link failure status of the far-end receive link as reported via ICP cells.")


class _ImaLinkTxLid_Type(Integer32):
    """Custom type imaLinkTxLid based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_ImaLinkTxLid_Type.__name__ = "Integer32"
_ImaLinkTxLid_Object = MibTableColumn
imaLinkTxLid = _ImaLinkTxLid_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 10),
    _ImaLinkTxLid_Type()
)
imaLinkTxLid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTxLid.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTxLid.setReference("ATM Forum IMA v1.1, Section 5.2.2.1 on page 26")
if mibBuilder.loadTexts:
    imaLinkTxLid.setDescription("The outgoing LID used currently on the link by the local end. This value has meaning only if the link belongs to an IMA group.")


class _ImaLinkRxLid_Type(Integer32):
    """Custom type imaLinkRxLid based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_ImaLinkRxLid_Type.__name__ = "Integer32"
_ImaLinkRxLid_Object = MibTableColumn
imaLinkRxLid = _ImaLinkRxLid_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 11),
    _ImaLinkRxLid_Type()
)
imaLinkRxLid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkRxLid.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkRxLid.setReference("ATM Forum IMA v1.1, Section 5.2.2.1 on page 26")
if mibBuilder.loadTexts:
    imaLinkRxLid.setDescription("The incoming LID used currently on the link by the remote end as reported via ICP cells. This value has meaning only if the link belongs to an IMA group.")
_ImaLinkRelDelay_Type = MilliSeconds
_ImaLinkRelDelay_Object = MibTableColumn
imaLinkRelDelay = _ImaLinkRelDelay_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 12),
    _ImaLinkRelDelay_Type()
)
imaLinkRelDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkRelDelay.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkRelDelay.setReference("ATM Forum IMA v1.1, Section 9.2 on page 45")
if mibBuilder.loadTexts:
    imaLinkRelDelay.setDescription("The latest measured delay on this link relative to the link, in the same IMA group, with the least delay.")
_ImaLinkImaViolations_Type = Counter32
_ImaLinkImaViolations_Object = MibTableColumn
imaLinkImaViolations = _ImaLinkImaViolations_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 13),
    _ImaLinkImaViolations_Type()
)
imaLinkImaViolations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkImaViolations.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkImaViolations.setReference("ATM Forum IMA v1.1, (R-125) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkImaViolations.setDescription("ICP violations: count of errored, invalid or missing ICP cells, except during SES-IMA or UAS-IMA conditions.")
_ImaLinkOifAnomalies_Type = Counter32
_ImaLinkOifAnomalies_Object = MibTableColumn
imaLinkOifAnomalies = _ImaLinkOifAnomalies_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 14),
    _ImaLinkOifAnomalies_Type()
)
imaLinkOifAnomalies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkOifAnomalies.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkOifAnomalies.setReference("ATM Forum IMA v1.1, (O-20) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkOifAnomalies.setDescription("The number of OIF anomalies, except during SES-IMA or UAS-IMA conditions, at the near-end. This is an optional attribute.")
_ImaLinkNeSevErroredSecs_Type = Counter32
_ImaLinkNeSevErroredSecs_Object = MibTableColumn
imaLinkNeSevErroredSecs = _ImaLinkNeSevErroredSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 15),
    _ImaLinkNeSevErroredSecs_Type()
)
imaLinkNeSevErroredSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkNeSevErroredSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkNeSevErroredSecs.setReference("ATM Forum IMA v1.1, (R-126) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkNeSevErroredSecs.setDescription("Count of one second intervals containing >= 30% of the ICP cells counted as IV-IMAs, or one or more link defects (e.g., LOS, OOF/LOF, AIS, or LCD), LIF defects, or LODS defects, except during UAS-IMA condition.")
_ImaLinkFeSevErroredSecs_Type = Counter32
_ImaLinkFeSevErroredSecs_Object = MibTableColumn
imaLinkFeSevErroredSecs = _ImaLinkFeSevErroredSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 16),
    _ImaLinkFeSevErroredSecs_Type()
)
imaLinkFeSevErroredSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkFeSevErroredSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkFeSevErroredSecs.setReference("ATM Forum IMA v1.1, (R-127) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkFeSevErroredSecs.setDescription("Count of one second intervals containing one or more RDI-IMA defects, except during UAS-IMA-FE condition.")
_ImaLinkNeUnavailSecs_Type = Counter32
_ImaLinkNeUnavailSecs_Object = MibTableColumn
imaLinkNeUnavailSecs = _ImaLinkNeUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 17),
    _ImaLinkNeUnavailSecs_Type()
)
imaLinkNeUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkNeUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkNeUnavailSecs.setReference("ATM Forum IMA v1.1, (R-128) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkNeUnavailSecs.setDescription("Count of unavailable seconds at near-end: unavailability begins at the onset of 10 contiguous SES-IMA and ends at the onset of 10 contiguous seconds with no SES-IMA.")
_ImaLinkFeUnavailSecs_Type = Counter32
_ImaLinkFeUnavailSecs_Object = MibTableColumn
imaLinkFeUnavailSecs = _ImaLinkFeUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 18),
    _ImaLinkFeUnavailSecs_Type()
)
imaLinkFeUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkFeUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkFeUnavailSecs.setReference("ATM Forum IMA v1.1, (R-129) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkFeUnavailSecs.setDescription("Count of unavailable seconds at far-end: unavailability begins at the onset of 10 contiguous SES-IMA-FE and ends at the onset of 10 contiguous seconds with no SES-IMA-FE.")
_ImaLinkNeTxUnusableSecs_Type = Counter32
_ImaLinkNeTxUnusableSecs_Object = MibTableColumn
imaLinkNeTxUnusableSecs = _ImaLinkNeTxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 19),
    _ImaLinkNeTxUnusableSecs_Type()
)
imaLinkNeTxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkNeTxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkNeTxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-130) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkNeTxUnusableSecs.setDescription("Tx Unusable seconds: count of Tx Unusable seconds at the near-end Tx LSM.")
_ImaLinkNeRxUnusableSecs_Type = Counter32
_ImaLinkNeRxUnusableSecs_Object = MibTableColumn
imaLinkNeRxUnusableSecs = _ImaLinkNeRxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 20),
    _ImaLinkNeRxUnusableSecs_Type()
)
imaLinkNeRxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkNeRxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkNeRxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-131) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkNeRxUnusableSecs.setDescription("Rx Unusable seconds: count of Rx Unusable seconds at the near-end Rx LSM.")
_ImaLinkFeTxUnusableSecs_Type = Counter32
_ImaLinkFeTxUnusableSecs_Object = MibTableColumn
imaLinkFeTxUnusableSecs = _ImaLinkFeTxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 21),
    _ImaLinkFeTxUnusableSecs_Type()
)
imaLinkFeTxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkFeTxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkFeTxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-132) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkFeTxUnusableSecs.setDescription("Tx Unusable seconds at far-end: count of seconds with Tx Unusable indications from the far-end Tx LSM.")
_ImaLinkFeRxUnusableSecs_Type = Counter32
_ImaLinkFeRxUnusableSecs_Object = MibTableColumn
imaLinkFeRxUnusableSecs = _ImaLinkFeRxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 22),
    _ImaLinkFeRxUnusableSecs_Type()
)
imaLinkFeRxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkFeRxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkFeRxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-133) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkFeRxUnusableSecs.setDescription("Rx Unusable seconds at far-end: count of seconds with Rx Unusable indications from the far-end Rx LSM.")
_ImaLinkNeTxNumFailures_Type = Counter32
_ImaLinkNeTxNumFailures_Object = MibTableColumn
imaLinkNeTxNumFailures = _ImaLinkNeTxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 23),
    _ImaLinkNeTxNumFailures_Type()
)
imaLinkNeTxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkNeTxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkNeTxNumFailures.setReference("ATM Forum IMA v1.1, (R-134) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkNeTxNumFailures.setDescription("The number of times a near-end transmit failure alarm condition has been entered on this link (i.e., some form of implementation specific transmit fault).")
_ImaLinkNeRxNumFailures_Type = Counter32
_ImaLinkNeRxNumFailures_Object = MibTableColumn
imaLinkNeRxNumFailures = _ImaLinkNeRxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 24),
    _ImaLinkNeRxNumFailures_Type()
)
imaLinkNeRxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkNeRxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkNeRxNumFailures.setReference("ATM Forum IMA v1.1, (R-135) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkNeRxNumFailures.setDescription("The number of times a near-end receive failure alarm condition has been entered on this link (i.e., LIF, LODS, RFI-IMA, Mis-Connected or some form of implementation specific receive fault).")
_ImaLinkFeTxNumFailures_Type = Counter32
_ImaLinkFeTxNumFailures_Object = MibTableColumn
imaLinkFeTxNumFailures = _ImaLinkFeTxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 25),
    _ImaLinkFeTxNumFailures_Type()
)
imaLinkFeTxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkFeTxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkFeTxNumFailures.setReference("ATM Forum IMA v1.1, (O-21) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkFeTxNumFailures.setDescription("The number of times a far-end transmit failure alarm condition has been entered on this link (i.e., Tx-Unusable-FE). This is an optional attribute.")
_ImaLinkFeRxNumFailures_Type = Counter32
_ImaLinkFeRxNumFailures_Object = MibTableColumn
imaLinkFeRxNumFailures = _ImaLinkFeRxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 26),
    _ImaLinkFeRxNumFailures_Type()
)
imaLinkFeRxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkFeRxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkFeRxNumFailures.setReference("ATM Forum IMA v1.1, (O-22) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkFeRxNumFailures.setDescription("The number of times a far-end receive failure alarm condition has been entered on this link (i.e., Rx-Unusable-FE). This is an optional attribute.")
_ImaLinkTxStuffs_Type = Counter32
_ImaLinkTxStuffs_Object = MibTableColumn
imaLinkTxStuffs = _ImaLinkTxStuffs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 27),
    _ImaLinkTxStuffs_Type()
)
imaLinkTxStuffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTxStuffs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTxStuffs.setReference("ATM Forum IMA v1.1, (O-23) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTxStuffs.setDescription("Count of stuff events inserted in the transmit direction. This is an optional attribute.")
_ImaLinkRxStuffs_Type = Counter32
_ImaLinkRxStuffs_Object = MibTableColumn
imaLinkRxStuffs = _ImaLinkRxStuffs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 28),
    _ImaLinkRxStuffs_Type()
)
imaLinkRxStuffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkRxStuffs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkRxStuffs.setReference("ATM Forum IMA v1.1, (O-24) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkRxStuffs.setDescription("Count of stuff events detected in the receive direction. This is an optional attribute.")


class _ImaLinkRxTestPattern_Type(Integer32):
    """Custom type imaLinkRxTestPattern based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_ImaLinkRxTestPattern_Type.__name__ = "Integer32"
_ImaLinkRxTestPattern_Object = MibTableColumn
imaLinkRxTestPattern = _ImaLinkRxTestPattern_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 29),
    _ImaLinkRxTestPattern_Type()
)
imaLinkRxTestPattern.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkRxTestPattern.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkRxTestPattern.setDescription("This object identifies the test pattern received in the ICP Cell (octet 17) on the link during the IMA Test Pattern Procedure. This value may then be compared to the transmitted test pattern.")
_ImaLinkTestProcStatus_Type = ImaTestProcStatus
_ImaLinkTestProcStatus_Object = MibTableColumn
imaLinkTestProcStatus = _ImaLinkTestProcStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 30),
    _ImaLinkTestProcStatus_Type()
)
imaLinkTestProcStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTestProcStatus.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTestProcStatus.setDescription("This value indicates the current state of the Test Pattern Procedure. If the value is disabled(1), the test is not running. A value of operating(2) means the test is running and no error has been found on this interface. A value of linkFail(3) means an error has been detected on this link during the test. Once an error is detected, the linkFail(3) value is latched until either this object is read or until the imaGroupTestProcStatus is moved to disabled(1). Once read, if the error no longer persists, a subsequent read will report the value operating(2).")


class _ImaLinkValidIntervals_Type(Integer32):
    """Custom type imaLinkValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_ImaLinkValidIntervals_Type.__name__ = "Integer32"
_ImaLinkValidIntervals_Object = MibTableColumn
imaLinkValidIntervals = _ImaLinkValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 31),
    _ImaLinkValidIntervals_Type()
)
imaLinkValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkValidIntervals.setReference("ATM Forum IMA v1.1, (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkValidIntervals.setDescription("The number of previous 15 minute intervals for which valid data was collected. The value will be 96 unless the IMA group table entry was created within the last 24 hours, in which case the value will be the number of complete 15 minute intervals since the IMA group table entry was created. In the case where the agent is a proxy, it is possible that some intervals are unavailable. In this case, this value is the maximum interval number for which valid data is available. This attribute is only mandatory when the IMA Link Interval Statistics and/or IMA Link Total Statistics objects are implemented.")


class _ImaLinkInvalidIntervals_Type(Integer32):
    """Custom type imaLinkInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_ImaLinkInvalidIntervals_Type.__name__ = "Integer32"
_ImaLinkInvalidIntervals_Object = MibTableColumn
imaLinkInvalidIntervals = _ImaLinkInvalidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 32),
    _ImaLinkInvalidIntervals_Type()
)
imaLinkInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkInvalidIntervals.setReference("ATM Forum IMA v1.1, (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkInvalidIntervals.setDescription("The number of intervals for which no valid data is available. This attribute is only mandatory when the IMA Link Interval Statistics and/or IMA Link Total Statistics objects are implemented.")


class _ImaLinkTimeElapsed_Type(Integer32):
    """Custom type imaLinkTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_ImaLinkTimeElapsed_Type.__name__ = "Integer32"
_ImaLinkTimeElapsed_Object = MibTableColumn
imaLinkTimeElapsed = _ImaLinkTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 4, 1, 33),
    _ImaLinkTimeElapsed_Type()
)
imaLinkTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTimeElapsed.setReference("ATM Forum IMA v1.1, (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the current measurement period. This attribute is only mandatory when the IMA Link Current Statistics are implemented.")
_ImaAlarmStatus_Type = ImaAlarmStatus
_ImaAlarmStatus_Object = MibScalar
imaAlarmStatus = _ImaAlarmStatus_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 5),
    _ImaAlarmStatus_Type()
)
imaAlarmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    imaAlarmStatus.setDescription("Status of the IMA alarm.")
_ImaAlarmType_Type = ImaAlarmType
_ImaAlarmType_Object = MibScalar
imaAlarmType = _ImaAlarmType_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 6),
    _ImaAlarmType_Type()
)
imaAlarmType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaAlarmType.setStatus("current")
if mibBuilder.loadTexts:
    imaAlarmType.setReference("ATM Forum IMA v1.1, Section 12.2.3 on page 79")
if mibBuilder.loadTexts:
    imaAlarmType.setDescription("The Type of IMA alarm declared or cleared. The value of ImaAlarmType identifies the type of alarm according to the definitions in the IMA specification.")
_ImaGroupCurrentTable_Object = MibTable
imaGroupCurrentTable = _ImaGroupCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 7)
)
if mibBuilder.loadTexts:
    imaGroupCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupCurrentTable.setDescription("The IMA Group Current table.")
_ImaGroupCurrentEntry_Object = MibTableRow
imaGroupCurrentEntry = _ImaGroupCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 7, 1)
)
imaGroupCurrentEntry.setIndexNames(
    (0, "IMA-MIB", "imaGroupIndex"),
)
if mibBuilder.loadTexts:
    imaGroupCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupCurrentEntry.setDescription("An entry in the IMA Group Current table.")
_ImaGroupCurrentUnavailSecs_Type = Gauge32
_ImaGroupCurrentUnavailSecs_Object = MibTableColumn
imaGroupCurrentUnavailSecs = _ImaGroupCurrentUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 7, 1, 1),
    _ImaGroupCurrentUnavailSecs_Type()
)
imaGroupCurrentUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupCurrentUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupCurrentUnavailSecs.setReference("ATM Forum IMA v1.1, Section 10.2.1 on page 55, (R-136) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupCurrentUnavailSecs.setDescription("Count of one second intervals where the IMA Group Traffic State Machine is Down in the current 15 minutes interval.")
_ImaGroupCurrentNeNumFailures_Type = Gauge32
_ImaGroupCurrentNeNumFailures_Object = MibTableColumn
imaGroupCurrentNeNumFailures = _ImaGroupCurrentNeNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 7, 1, 2),
    _ImaGroupCurrentNeNumFailures_Type()
)
imaGroupCurrentNeNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupCurrentNeNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupCurrentNeNumFailures.setReference("ATM Forum IMA v1.1, (R-137) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupCurrentNeNumFailures.setDescription("The number of times a near-end group failure (Config-Aborted, Insufficient-Links) has been reported in the current 15 minutes interval.")
_ImaGroupCurrentFeNumFailures_Type = Gauge32
_ImaGroupCurrentFeNumFailures_Object = MibTableColumn
imaGroupCurrentFeNumFailures = _ImaGroupCurrentFeNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 7, 1, 3),
    _ImaGroupCurrentFeNumFailures_Type()
)
imaGroupCurrentFeNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupCurrentFeNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupCurrentFeNumFailures.setReference("ATM Forum IMA v1.1, (O-25) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupCurrentFeNumFailures.setDescription("The number of times a far-end group failure (Config-Aborted-FE, Insufficient-Links-FE, Blocked-FE) has been reported in the current 15 minutes interval. This is an optional attribute.")
_ImaGroupIntervalTable_Object = MibTable
imaGroupIntervalTable = _ImaGroupIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 8)
)
if mibBuilder.loadTexts:
    imaGroupIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupIntervalTable.setDescription("The IMA Group Interval table.")
_ImaGroupIntervalEntry_Object = MibTableRow
imaGroupIntervalEntry = _ImaGroupIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 8, 1)
)
imaGroupIntervalEntry.setIndexNames(
    (0, "IMA-MIB", "imaGroupIndex"),
    (0, "IMA-MIB", "imaGroupIntervalNumber"),
)
if mibBuilder.loadTexts:
    imaGroupIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupIntervalEntry.setDescription("An entry in the IMA Group Interval table.")


class _ImaGroupIntervalNumber_Type(Integer32):
    """Custom type imaGroupIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_ImaGroupIntervalNumber_Type.__name__ = "Integer32"
_ImaGroupIntervalNumber_Object = MibTableColumn
imaGroupIntervalNumber = _ImaGroupIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 8, 1, 1),
    _ImaGroupIntervalNumber_Type()
)
imaGroupIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    imaGroupIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupIntervalNumber.setDescription("A number between 1 and 96, where 1 is the most recently completed 15 minute interval and 96 is the least recently completed 15 minutes interval (assuming that all 96 intervals are valid).")
_ImaGroupIntervalUnavailSecs_Type = Gauge32
_ImaGroupIntervalUnavailSecs_Object = MibTableColumn
imaGroupIntervalUnavailSecs = _ImaGroupIntervalUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 8, 1, 2),
    _ImaGroupIntervalUnavailSecs_Type()
)
imaGroupIntervalUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupIntervalUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupIntervalUnavailSecs.setReference("ATM Forum IMA v1.1, Section 10.2.1 on page 55, (R-136) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupIntervalUnavailSecs.setDescription("Count of one second intervals where the IMA Group Traffic State Machine is Down in one of the previous 96, individual 15 minute, intervals.")
_ImaGroupIntervalNeNumFailures_Type = Gauge32
_ImaGroupIntervalNeNumFailures_Object = MibTableColumn
imaGroupIntervalNeNumFailures = _ImaGroupIntervalNeNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 8, 1, 3),
    _ImaGroupIntervalNeNumFailures_Type()
)
imaGroupIntervalNeNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupIntervalNeNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupIntervalNeNumFailures.setReference("ATM Forum IMA v1.1, (R-137) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupIntervalNeNumFailures.setDescription("The number of times a near-end group failure (Config-Aborted, Insufficient-Links) has been reported in one of the previous 96, individual 15 minute, intervals.")
_ImaGroupIntervalFeNumFailures_Type = Gauge32
_ImaGroupIntervalFeNumFailures_Object = MibTableColumn
imaGroupIntervalFeNumFailures = _ImaGroupIntervalFeNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 8, 1, 4),
    _ImaGroupIntervalFeNumFailures_Type()
)
imaGroupIntervalFeNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupIntervalFeNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupIntervalFeNumFailures.setReference("ATM Forum IMA v1.1, (O-25) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupIntervalFeNumFailures.setDescription("The number of times a far-end group failure (Config-Aborted-FE, Insufficient-Links-FE, Blocked-FE) has been reported in one of the previous 96, individual 15 minute, intervals. This is an optional attribute.")
_ImaGroupTotalTable_Object = MibTable
imaGroupTotalTable = _ImaGroupTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 9)
)
if mibBuilder.loadTexts:
    imaGroupTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTotalTable.setDescription("The IMA Group Total table.")
_ImaGroupTotalEntry_Object = MibTableRow
imaGroupTotalEntry = _ImaGroupTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 9, 1)
)
imaGroupTotalEntry.setIndexNames(
    (0, "IMA-MIB", "imaGroupIndex"),
)
if mibBuilder.loadTexts:
    imaGroupTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTotalEntry.setDescription("An entry in the IMA Group Total table.")
_ImaGroupTotalUnavailSecs_Type = Gauge32
_ImaGroupTotalUnavailSecs_Object = MibTableColumn
imaGroupTotalUnavailSecs = _ImaGroupTotalUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 9, 1, 1),
    _ImaGroupTotalUnavailSecs_Type()
)
imaGroupTotalUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupTotalUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTotalUnavailSecs.setReference("ATM Forum IMA v1.1, Section 10.2.1 on page 55, (R-136) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupTotalUnavailSecs.setDescription("Count of one second intervals where the IMA Group Traffic State Machine is Down in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaGroupTotalNeNumFailures_Type = Gauge32
_ImaGroupTotalNeNumFailures_Object = MibTableColumn
imaGroupTotalNeNumFailures = _ImaGroupTotalNeNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 9, 1, 2),
    _ImaGroupTotalNeNumFailures_Type()
)
imaGroupTotalNeNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupTotalNeNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTotalNeNumFailures.setReference("ATM Forum IMA v1.1, (R-137) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupTotalNeNumFailures.setDescription("The number of times a near-end group failure (Config-Aborted, Insufficient-Links) has been reported in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaGroupTotalFeNumFailures_Type = Gauge32
_ImaGroupTotalFeNumFailures_Object = MibTableColumn
imaGroupTotalFeNumFailures = _ImaGroupTotalFeNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 9, 1, 3),
    _ImaGroupTotalFeNumFailures_Type()
)
imaGroupTotalFeNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaGroupTotalFeNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupTotalFeNumFailures.setReference("ATM Forum IMA v1.1, (O-25) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaGroupTotalFeNumFailures.setDescription("The number of times a far-end group failure (Config-Aborted-FE, Insufficient-Links-FE, Blocked-FE) has been reported in the previous 24 hour interval. Invalid 15 minute intervals count as 0. This is an optional attribute.")
_ImaLinkCurrentTable_Object = MibTable
imaLinkCurrentTable = _ImaLinkCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10)
)
if mibBuilder.loadTexts:
    imaLinkCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentTable.setDescription("The IMA Link Current table.")
_ImaLinkCurrentEntry_Object = MibTableRow
imaLinkCurrentEntry = _ImaLinkCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1)
)
imaLinkCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    imaLinkCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentEntry.setDescription("An entry in the IMA Link Current table.")
_ImaLinkCurrentImaViolations_Type = Gauge32
_ImaLinkCurrentImaViolations_Object = MibTableColumn
imaLinkCurrentImaViolations = _ImaLinkCurrentImaViolations_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 1),
    _ImaLinkCurrentImaViolations_Type()
)
imaLinkCurrentImaViolations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentImaViolations.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentImaViolations.setReference("ATM Forum IMA v1.1, (R-125) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentImaViolations.setDescription("ICP violations: count of errored, invalid or missing ICP cells, except during SES-IMA or UAS-IMA conditions, in the current 15 minute interval.")
_ImaLinkCurrentOifAnomalies_Type = Gauge32
_ImaLinkCurrentOifAnomalies_Object = MibTableColumn
imaLinkCurrentOifAnomalies = _ImaLinkCurrentOifAnomalies_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 2),
    _ImaLinkCurrentOifAnomalies_Type()
)
imaLinkCurrentOifAnomalies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentOifAnomalies.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentOifAnomalies.setReference("ATM Forum IMA v1.1, (O-20) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentOifAnomalies.setDescription("The number of OIF anomalies, except during SES-IMA or UAS-IMA conditions, at the near-end in the current 15 minute interval. This is an optional attribute.")
_ImaLinkCurrentNeSevErroredSecs_Type = Gauge32
_ImaLinkCurrentNeSevErroredSecs_Object = MibTableColumn
imaLinkCurrentNeSevErroredSecs = _ImaLinkCurrentNeSevErroredSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 3),
    _ImaLinkCurrentNeSevErroredSecs_Type()
)
imaLinkCurrentNeSevErroredSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentNeSevErroredSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentNeSevErroredSecs.setReference("ATM Forum IMA v1.1, (R-126) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentNeSevErroredSecs.setDescription("Count of one second intervals containing >= 30% of the ICP cells counted as IV-IMAs, or one or more link defects (e.g., LOS, OOF/LOF, AIS, or LCD), LIF defects, or LODS defects, except during UAS-IMA condition, in the current 15 minute interval.")
_ImaLinkCurrentFeSevErroredSecs_Type = Gauge32
_ImaLinkCurrentFeSevErroredSecs_Object = MibTableColumn
imaLinkCurrentFeSevErroredSecs = _ImaLinkCurrentFeSevErroredSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 4),
    _ImaLinkCurrentFeSevErroredSecs_Type()
)
imaLinkCurrentFeSevErroredSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentFeSevErroredSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentFeSevErroredSecs.setReference("ATM Forum IMA v1.1, (R-127) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentFeSevErroredSecs.setDescription("Count of one second intervals containing one or more RDI-IMA defects, except during UAS-IMA-FE condition, in the current 15 minute interval.")
_ImaLinkCurrentNeUnavailSecs_Type = Gauge32
_ImaLinkCurrentNeUnavailSecs_Object = MibTableColumn
imaLinkCurrentNeUnavailSecs = _ImaLinkCurrentNeUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 5),
    _ImaLinkCurrentNeUnavailSecs_Type()
)
imaLinkCurrentNeUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentNeUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentNeUnavailSecs.setReference("ATM Forum IMA v1.1, (R-128) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentNeUnavailSecs.setDescription("Count of unavailable seconds at near-end in the current 15 minute interval: unavailability begins at the onset of 10 contiguous SES-IMA and ends at the onset of 10 contiguous seconds with no SES-IMA.")
_ImaLinkCurrentFeUnavailSecs_Type = Gauge32
_ImaLinkCurrentFeUnavailSecs_Object = MibTableColumn
imaLinkCurrentFeUnavailSecs = _ImaLinkCurrentFeUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 6),
    _ImaLinkCurrentFeUnavailSecs_Type()
)
imaLinkCurrentFeUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentFeUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentFeUnavailSecs.setReference("ATM Forum IMA v1.1, (R-129) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentFeUnavailSecs.setDescription("Count of unavailable seconds at far-end in the current 15 minute interval: unavailability begins at the onset of 10 contiguous SES-IMA-FE and ends at the onset of 10 contiguous seconds with no SES-IMA-FE.")
_ImaLinkCurrentNeTxUnusableSecs_Type = Gauge32
_ImaLinkCurrentNeTxUnusableSecs_Object = MibTableColumn
imaLinkCurrentNeTxUnusableSecs = _ImaLinkCurrentNeTxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 7),
    _ImaLinkCurrentNeTxUnusableSecs_Type()
)
imaLinkCurrentNeTxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentNeTxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentNeTxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-130) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentNeTxUnusableSecs.setDescription("Tx Unusable seconds: count of Unusable seconds at the near-end Tx LSM in the current 15 minute interval.")
_ImaLinkCurrentNeRxUnusableSecs_Type = Gauge32
_ImaLinkCurrentNeRxUnusableSecs_Object = MibTableColumn
imaLinkCurrentNeRxUnusableSecs = _ImaLinkCurrentNeRxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 8),
    _ImaLinkCurrentNeRxUnusableSecs_Type()
)
imaLinkCurrentNeRxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentNeRxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentNeRxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-131) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentNeRxUnusableSecs.setDescription("Rx Unusable seconds: count of Unusable seconds at the near-end Rx LSM in the current 15 minute interval.")
_ImaLinkCurrentFeTxUnusableSecs_Type = Gauge32
_ImaLinkCurrentFeTxUnusableSecs_Object = MibTableColumn
imaLinkCurrentFeTxUnusableSecs = _ImaLinkCurrentFeTxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 9),
    _ImaLinkCurrentFeTxUnusableSecs_Type()
)
imaLinkCurrentFeTxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentFeTxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentFeTxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-132) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentFeTxUnusableSecs.setDescription("Tx Unusable seconds at far-end: count of seconds with Tx Unusable indications from the far-end Tx LSM in the current 15 minute interval.")
_ImaLinkCurrentFeRxUnusableSecs_Type = Gauge32
_ImaLinkCurrentFeRxUnusableSecs_Object = MibTableColumn
imaLinkCurrentFeRxUnusableSecs = _ImaLinkCurrentFeRxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 10),
    _ImaLinkCurrentFeRxUnusableSecs_Type()
)
imaLinkCurrentFeRxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentFeRxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentFeRxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-133) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentFeRxUnusableSecs.setDescription("Rx Unusable seconds at far-end: count of seconds with Rx Unusable indications from the far-end Rx LSM in the current 15 minute interval.")
_ImaLinkCurrentNeTxNumFailures_Type = Gauge32
_ImaLinkCurrentNeTxNumFailures_Object = MibTableColumn
imaLinkCurrentNeTxNumFailures = _ImaLinkCurrentNeTxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 11),
    _ImaLinkCurrentNeTxNumFailures_Type()
)
imaLinkCurrentNeTxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentNeTxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentNeTxNumFailures.setReference("ATM Forum IMA v1.1, (R-134) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentNeTxNumFailures.setDescription("The number of times a near-end transmit failure alarm condition has been entered on this link (i.e., some form of implementation specific transmit fault) in the current 15 minute interval.")
_ImaLinkCurrentNeRxNumFailures_Type = Gauge32
_ImaLinkCurrentNeRxNumFailures_Object = MibTableColumn
imaLinkCurrentNeRxNumFailures = _ImaLinkCurrentNeRxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 12),
    _ImaLinkCurrentNeRxNumFailures_Type()
)
imaLinkCurrentNeRxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentNeRxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentNeRxNumFailures.setReference("ATM Forum IMA v1.1, (R-135) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentNeRxNumFailures.setDescription("The number of times a near-end receive failure alarm condition has been entered on this link (i.e., LIF, LODS, RFI-IMA, Mis-Connected, or some form of implementation specific receive fault) in the current 15 minute interval.")
_ImaLinkCurrentFeTxNumFailures_Type = Gauge32
_ImaLinkCurrentFeTxNumFailures_Object = MibTableColumn
imaLinkCurrentFeTxNumFailures = _ImaLinkCurrentFeTxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 13),
    _ImaLinkCurrentFeTxNumFailures_Type()
)
imaLinkCurrentFeTxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentFeTxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentFeTxNumFailures.setReference("ATM Forum IMA v1.1, (O-21) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentFeTxNumFailures.setDescription("The number of times a far-end transmit failure alarm condition has been entered on this link (i.e., Tx-Unusable-FE) in the current 15 minute interval. This is an optional attribute.")
_ImaLinkCurrentFeRxNumFailures_Type = Gauge32
_ImaLinkCurrentFeRxNumFailures_Object = MibTableColumn
imaLinkCurrentFeRxNumFailures = _ImaLinkCurrentFeRxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 14),
    _ImaLinkCurrentFeRxNumFailures_Type()
)
imaLinkCurrentFeRxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentFeRxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentFeRxNumFailures.setReference("ATM Forum IMA v1.1, (O-22) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentFeRxNumFailures.setDescription("The number of times a far-end receive failure alarm condition has been entered on this link (i.e., Rx-Unusable-FE) in the current 15 minute interval. This is an optional attribute.")
_ImaLinkCurrentTxStuffs_Type = Gauge32
_ImaLinkCurrentTxStuffs_Object = MibTableColumn
imaLinkCurrentTxStuffs = _ImaLinkCurrentTxStuffs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 15),
    _ImaLinkCurrentTxStuffs_Type()
)
imaLinkCurrentTxStuffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentTxStuffs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentTxStuffs.setReference("ATM Forum IMA v1.1, (O-23) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentTxStuffs.setDescription("Count of stuff events inserted in the transmit direction in the current 15 minute interval. This is an optional attribute.")
_ImaLinkCurrentRxStuffs_Type = Gauge32
_ImaLinkCurrentRxStuffs_Object = MibTableColumn
imaLinkCurrentRxStuffs = _ImaLinkCurrentRxStuffs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 10, 1, 16),
    _ImaLinkCurrentRxStuffs_Type()
)
imaLinkCurrentRxStuffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkCurrentRxStuffs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkCurrentRxStuffs.setReference("ATM Forum IMA v1.1, (O-24) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkCurrentRxStuffs.setDescription("Count of stuff events detected in the receive direction in the current 15 minute interval. This is an optional attribute.")
_ImaLinkIntervalTable_Object = MibTable
imaLinkIntervalTable = _ImaLinkIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11)
)
if mibBuilder.loadTexts:
    imaLinkIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalTable.setDescription("The IMA Link Interval table.")
_ImaLinkIntervalEntry_Object = MibTableRow
imaLinkIntervalEntry = _ImaLinkIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1)
)
imaLinkIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "IMA-MIB", "imaLinkIntervalNumber"),
)
if mibBuilder.loadTexts:
    imaLinkIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalEntry.setDescription("An entry in the IMA Link Interval table.")


class _ImaLinkIntervalNumber_Type(Integer32):
    """Custom type imaLinkIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_ImaLinkIntervalNumber_Type.__name__ = "Integer32"
_ImaLinkIntervalNumber_Object = MibTableColumn
imaLinkIntervalNumber = _ImaLinkIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 1),
    _ImaLinkIntervalNumber_Type()
)
imaLinkIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    imaLinkIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalNumber.setDescription("A number between 1 and 96, where 1 is the most recently completed 15 minute interval and 96 is the least recently completed 15 minutes interval (assuming that all 96 intervals are valid).")
_ImaLinkIntervalImaViolations_Type = Gauge32
_ImaLinkIntervalImaViolations_Object = MibTableColumn
imaLinkIntervalImaViolations = _ImaLinkIntervalImaViolations_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 2),
    _ImaLinkIntervalImaViolations_Type()
)
imaLinkIntervalImaViolations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalImaViolations.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalImaViolations.setReference("ATM Forum IMA v1.1, (R-125) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalImaViolations.setDescription("ICP violations: count of errored, invalid or missing ICP cells, except during SES-IMA or UAS-IMA conditions, in one of the previous 96, individual 15 minute, intervals.")
_ImaLinkIntervalOifAnomalies_Type = Gauge32
_ImaLinkIntervalOifAnomalies_Object = MibTableColumn
imaLinkIntervalOifAnomalies = _ImaLinkIntervalOifAnomalies_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 3),
    _ImaLinkIntervalOifAnomalies_Type()
)
imaLinkIntervalOifAnomalies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalOifAnomalies.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalOifAnomalies.setReference("ATM Forum IMA v1.1, (O-20) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalOifAnomalies.setDescription("The number of OIF anomalies, except during SES-IMA or UAS-IMA conditions, at the near-end in one of the previous 96, individual 15 minute, intervals. This is an optional attribute.")
_ImaLinkIntervalNeSevErroredSecs_Type = Gauge32
_ImaLinkIntervalNeSevErroredSecs_Object = MibTableColumn
imaLinkIntervalNeSevErroredSecs = _ImaLinkIntervalNeSevErroredSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 4),
    _ImaLinkIntervalNeSevErroredSecs_Type()
)
imaLinkIntervalNeSevErroredSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalNeSevErroredSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalNeSevErroredSecs.setReference("ATM Forum IMA v1.1, (R-126) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalNeSevErroredSecs.setDescription("Count of one second intervals containing >= 30% of the ICP cells counted as IV-IMAs, or one or more link defects (e.g., LOS, OOF/LOF, AIS, or LCD), LIF defects, or LODS defects, except during UAS-IMA condition, in one of the previous 96, individual 15 minute, intervals.")
_ImaLinkIntervalFeSevErroredSecs_Type = Gauge32
_ImaLinkIntervalFeSevErroredSecs_Object = MibTableColumn
imaLinkIntervalFeSevErroredSecs = _ImaLinkIntervalFeSevErroredSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 5),
    _ImaLinkIntervalFeSevErroredSecs_Type()
)
imaLinkIntervalFeSevErroredSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalFeSevErroredSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalFeSevErroredSecs.setReference("ATM Forum IMA v1.1, (R-127) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalFeSevErroredSecs.setDescription("Count of one second intervals containing one or more RDI-IMA defects, except during UAS-IMA-FE condition, in one of the previous 96, individual 15 minute, intervals.")
_ImaLinkIntervalNeUnavailSecs_Type = Gauge32
_ImaLinkIntervalNeUnavailSecs_Object = MibTableColumn
imaLinkIntervalNeUnavailSecs = _ImaLinkIntervalNeUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 6),
    _ImaLinkIntervalNeUnavailSecs_Type()
)
imaLinkIntervalNeUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalNeUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalNeUnavailSecs.setReference("ATM Forum IMA v1.1, (R-128) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalNeUnavailSecs.setDescription("Count of unavailable seconds at near-end in one of the previous 96, individual 15 minute, intervals: unavailability begins at the onset of 10 contiguous SES-IMA and ends at the onset of 10 contiguous seconds with no SES-IMA.")
_ImaLinkIntervalFeUnavailSecs_Type = Gauge32
_ImaLinkIntervalFeUnavailSecs_Object = MibTableColumn
imaLinkIntervalFeUnavailSecs = _ImaLinkIntervalFeUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 7),
    _ImaLinkIntervalFeUnavailSecs_Type()
)
imaLinkIntervalFeUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalFeUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalFeUnavailSecs.setReference("ATM Forum IMA v1.1, (R-129) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalFeUnavailSecs.setDescription("Count of unavailable seconds at far-end in one of the previous 96, individual 15 minute, intervals: unavailability begins at the onset of 10 contiguous SES-IMA-FE and ends at the onset of 10 contiguous seconds with no SES-IMA-FE.")
_ImaLinkIntervalNeTxUnusableSecs_Type = Gauge32
_ImaLinkIntervalNeTxUnusableSecs_Object = MibTableColumn
imaLinkIntervalNeTxUnusableSecs = _ImaLinkIntervalNeTxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 8),
    _ImaLinkIntervalNeTxUnusableSecs_Type()
)
imaLinkIntervalNeTxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalNeTxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalNeTxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-130) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalNeTxUnusableSecs.setDescription("Tx Unusable seconds: count of Unusable seconds at the near-end Tx LSM in one of the previous 96, individual 15 minute, intervals.")
_ImaLinkIntervalNeRxUnusableSecs_Type = Gauge32
_ImaLinkIntervalNeRxUnusableSecs_Object = MibTableColumn
imaLinkIntervalNeRxUnusableSecs = _ImaLinkIntervalNeRxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 9),
    _ImaLinkIntervalNeRxUnusableSecs_Type()
)
imaLinkIntervalNeRxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalNeRxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalNeRxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-131) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalNeRxUnusableSecs.setDescription("Rx Unusable seconds: count of Unusable seconds at the near-end Rx LSM in one of the previous 96, individual 15 minute, intervals.")
_ImaLinkIntervalFeTxUnusableSecs_Type = Gauge32
_ImaLinkIntervalFeTxUnusableSecs_Object = MibTableColumn
imaLinkIntervalFeTxUnusableSecs = _ImaLinkIntervalFeTxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 10),
    _ImaLinkIntervalFeTxUnusableSecs_Type()
)
imaLinkIntervalFeTxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalFeTxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalFeTxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-132) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalFeTxUnusableSecs.setDescription("Tx Unusable seconds at far-end: count of seconds with Tx Unusable indications from the far-end Tx LSM in one of the previous 96, individual 15 minute, intervals.")
_ImaLinkIntervalFeRxUnusableSecs_Type = Gauge32
_ImaLinkIntervalFeRxUnusableSecs_Object = MibTableColumn
imaLinkIntervalFeRxUnusableSecs = _ImaLinkIntervalFeRxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 11),
    _ImaLinkIntervalFeRxUnusableSecs_Type()
)
imaLinkIntervalFeRxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalFeRxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalFeRxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-133) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalFeRxUnusableSecs.setDescription("Rx Unusable seconds at far-end: count of seconds with Rx Unusable indications from the far-end Rx LSM in one of the previous 96, individual 15 minute, intervals.")
_ImaLinkIntervalNeTxNumFailures_Type = Gauge32
_ImaLinkIntervalNeTxNumFailures_Object = MibTableColumn
imaLinkIntervalNeTxNumFailures = _ImaLinkIntervalNeTxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 12),
    _ImaLinkIntervalNeTxNumFailures_Type()
)
imaLinkIntervalNeTxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalNeTxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalNeTxNumFailures.setReference("ATM Forum IMA v1.1, (R-134) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalNeTxNumFailures.setDescription("The number of times a near-end transmit failure alarm condition has been entered on this link (i.e., some form of implementation specific transmit fault) in one of the previous 96, individual 15 minute, intervals.")
_ImaLinkIntervalNeRxNumFailures_Type = Gauge32
_ImaLinkIntervalNeRxNumFailures_Object = MibTableColumn
imaLinkIntervalNeRxNumFailures = _ImaLinkIntervalNeRxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 13),
    _ImaLinkIntervalNeRxNumFailures_Type()
)
imaLinkIntervalNeRxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalNeRxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalNeRxNumFailures.setReference("ATM Forum IMA v1.1, (R-135) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalNeRxNumFailures.setDescription("The number of times a near-end receive failure alarm condition has been entered on this link (i.e., LIF, LODS, RFI-IMA, Mis-Connected, or some form of implementation specific receive fault) in one of the previous 96, individual 15 minute, intervals.")
_ImaLinkIntervalFeTxNumFailures_Type = Gauge32
_ImaLinkIntervalFeTxNumFailures_Object = MibTableColumn
imaLinkIntervalFeTxNumFailures = _ImaLinkIntervalFeTxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 14),
    _ImaLinkIntervalFeTxNumFailures_Type()
)
imaLinkIntervalFeTxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalFeTxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalFeTxNumFailures.setReference("ATM Forum IMA v1.1, (O-21) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalFeTxNumFailures.setDescription("The number of times a far-end transmit failure alarm condition has been entered on this link (i.e., Tx-Unusable-FE) in one of the previous 96, individual 15 minute, intervals. This is an optional attribute.")
_ImaLinkIntervalFeRxNumFailures_Type = Gauge32
_ImaLinkIntervalFeRxNumFailures_Object = MibTableColumn
imaLinkIntervalFeRxNumFailures = _ImaLinkIntervalFeRxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 15),
    _ImaLinkIntervalFeRxNumFailures_Type()
)
imaLinkIntervalFeRxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalFeRxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalFeRxNumFailures.setReference("ATM Forum IMA v1.1, (O-22) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalFeRxNumFailures.setDescription("The number of times a far-end receive failure alarm condition has been entered on this link (i.e., Rx-Unusable-FE) in one of the previous 96, individual 15 minute, intervals. This is an optional attribute.")
_ImaLinkIntervalTxStuffs_Type = Gauge32
_ImaLinkIntervalTxStuffs_Object = MibTableColumn
imaLinkIntervalTxStuffs = _ImaLinkIntervalTxStuffs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 16),
    _ImaLinkIntervalTxStuffs_Type()
)
imaLinkIntervalTxStuffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalTxStuffs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalTxStuffs.setReference("ATM Forum IMA v1.1, (O-23) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalTxStuffs.setDescription("Count of stuff events inserted in the transmit direction in one of the previous 96, individual 15 minute, intervals. This is an optional attribute.")
_ImaLinkIntervalRxStuffs_Type = Gauge32
_ImaLinkIntervalRxStuffs_Object = MibTableColumn
imaLinkIntervalRxStuffs = _ImaLinkIntervalRxStuffs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 11, 1, 17),
    _ImaLinkIntervalRxStuffs_Type()
)
imaLinkIntervalRxStuffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkIntervalRxStuffs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalRxStuffs.setReference("ATM Forum IMA v1.1, (O-24) and (O-26) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkIntervalRxStuffs.setDescription("Count of stuff events detected in the receive direction in one of the previous 96, individual 15 minute, intervals. This is an optional attribute.")
_ImaLinkTotalTable_Object = MibTable
imaLinkTotalTable = _ImaLinkTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12)
)
if mibBuilder.loadTexts:
    imaLinkTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalTable.setDescription("The IMA Link Total table.")
_ImaLinkTotalEntry_Object = MibTableRow
imaLinkTotalEntry = _ImaLinkTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1)
)
imaLinkTotalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    imaLinkTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalEntry.setDescription("An entry in the IMA Link Total table.")
_ImaLinkTotalImaViolations_Type = Gauge32
_ImaLinkTotalImaViolations_Object = MibTableColumn
imaLinkTotalImaViolations = _ImaLinkTotalImaViolations_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 1),
    _ImaLinkTotalImaViolations_Type()
)
imaLinkTotalImaViolations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalImaViolations.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalImaViolations.setReference("ATM Forum IMA v1.1, (R-125) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalImaViolations.setDescription("ICP violations: count of errored, invalid or missing ICP cells, except during SES-IMA or UAS-IMA conditions, in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalOifAnomalies_Type = Gauge32
_ImaLinkTotalOifAnomalies_Object = MibTableColumn
imaLinkTotalOifAnomalies = _ImaLinkTotalOifAnomalies_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 2),
    _ImaLinkTotalOifAnomalies_Type()
)
imaLinkTotalOifAnomalies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalOifAnomalies.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalOifAnomalies.setReference("ATM Forum IMA v1.1, (O-20) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalOifAnomalies.setDescription("The number of OIF anomalies, except during SES-IMA or UAS-IMA conditions, at the near-end in the previous 24 hour interval. Invalid 15 minute intervals count as 0. This is an optional attribute.")
_ImaLinkTotalNeSevErroredSecs_Type = Gauge32
_ImaLinkTotalNeSevErroredSecs_Object = MibTableColumn
imaLinkTotalNeSevErroredSecs = _ImaLinkTotalNeSevErroredSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 3),
    _ImaLinkTotalNeSevErroredSecs_Type()
)
imaLinkTotalNeSevErroredSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalNeSevErroredSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalNeSevErroredSecs.setReference("ATM Forum IMA v1.1, (R-126) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalNeSevErroredSecs.setDescription("Count of one second intervals containing >= 30% of the ICP cells counted as IV-IMAs, or one or more link defects (e.g., LOS, OOF/LOF, AIS, or LCD), LIF defects, or LODS defects, except during UAS-IMA condition, in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalFeSevErroredSecs_Type = Gauge32
_ImaLinkTotalFeSevErroredSecs_Object = MibTableColumn
imaLinkTotalFeSevErroredSecs = _ImaLinkTotalFeSevErroredSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 4),
    _ImaLinkTotalFeSevErroredSecs_Type()
)
imaLinkTotalFeSevErroredSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalFeSevErroredSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalFeSevErroredSecs.setReference("ATM Forum IMA v1.1, (R-127) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalFeSevErroredSecs.setDescription("Count of one second intervals containing one or more RDI-IMA defects, except during UAS-IMA-FE condition, in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalNeUnavailSecs_Type = Gauge32
_ImaLinkTotalNeUnavailSecs_Object = MibTableColumn
imaLinkTotalNeUnavailSecs = _ImaLinkTotalNeUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 5),
    _ImaLinkTotalNeUnavailSecs_Type()
)
imaLinkTotalNeUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalNeUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalNeUnavailSecs.setReference("ATM Forum IMA v1.1, (R-128) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalNeUnavailSecs.setDescription("Count of unavailable seconds at near-end in the previous 24 hour interval: unavailability begins at the onset of 10 contiguous SES-IMA and ends at the onset of 10 contiguous seconds with no SES-IMA. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalFeUnavailSecs_Type = Gauge32
_ImaLinkTotalFeUnavailSecs_Object = MibTableColumn
imaLinkTotalFeUnavailSecs = _ImaLinkTotalFeUnavailSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 6),
    _ImaLinkTotalFeUnavailSecs_Type()
)
imaLinkTotalFeUnavailSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalFeUnavailSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalFeUnavailSecs.setReference("ATM Forum IMA v1.1, (R-129) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalFeUnavailSecs.setDescription("Count of unavailable seconds at far-end in the previous 24 hour interval: unavailability begins at the onset of 10 contiguous SES-IMA-FE and ends at the onset of 10 contiguous seconds with no SES-IMA-FE. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalNeTxUnusableSecs_Type = Gauge32
_ImaLinkTotalNeTxUnusableSecs_Object = MibTableColumn
imaLinkTotalNeTxUnusableSecs = _ImaLinkTotalNeTxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 7),
    _ImaLinkTotalNeTxUnusableSecs_Type()
)
imaLinkTotalNeTxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalNeTxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalNeTxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-130) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalNeTxUnusableSecs.setDescription("Tx Unusable seconds: count of Unusable seconds at the near-end Tx LSM in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalNeRxUnusableSecs_Type = Gauge32
_ImaLinkTotalNeRxUnusableSecs_Object = MibTableColumn
imaLinkTotalNeRxUnusableSecs = _ImaLinkTotalNeRxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 8),
    _ImaLinkTotalNeRxUnusableSecs_Type()
)
imaLinkTotalNeRxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalNeRxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalNeRxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-131) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalNeRxUnusableSecs.setDescription("Rx Unusable seconds: count of Unusable seconds at the near-end Rx LSM in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalFeTxUnusableSecs_Type = Gauge32
_ImaLinkTotalFeTxUnusableSecs_Object = MibTableColumn
imaLinkTotalFeTxUnusableSecs = _ImaLinkTotalFeTxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 9),
    _ImaLinkTotalFeTxUnusableSecs_Type()
)
imaLinkTotalFeTxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalFeTxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalFeTxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-132) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalFeTxUnusableSecs.setDescription("Tx Unusable seconds at far-end: count of seconds with Tx Unusable indications from the far-end Tx LSM in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalFeRxUnusableSecs_Type = Gauge32
_ImaLinkTotalFeRxUnusableSecs_Object = MibTableColumn
imaLinkTotalFeRxUnusableSecs = _ImaLinkTotalFeRxUnusableSecs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 10),
    _ImaLinkTotalFeRxUnusableSecs_Type()
)
imaLinkTotalFeRxUnusableSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalFeRxUnusableSecs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalFeRxUnusableSecs.setReference("ATM Forum IMA v1.1, (R-133) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalFeRxUnusableSecs.setDescription("Rx Unusable seconds at far-end: count of seconds with Rx Unusable indications from the far-end Rx LSM in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalNeTxNumFailures_Type = Gauge32
_ImaLinkTotalNeTxNumFailures_Object = MibTableColumn
imaLinkTotalNeTxNumFailures = _ImaLinkTotalNeTxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 11),
    _ImaLinkTotalNeTxNumFailures_Type()
)
imaLinkTotalNeTxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalNeTxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalNeTxNumFailures.setReference("ATM Forum IMA v1.1, (R-134) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalNeTxNumFailures.setDescription("The number of times a near-end transmit failure alarm condition has been entered on this link (i.e., some form of implementation specific transmit fault) in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalNeRxNumFailures_Type = Gauge32
_ImaLinkTotalNeRxNumFailures_Object = MibTableColumn
imaLinkTotalNeRxNumFailures = _ImaLinkTotalNeRxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 12),
    _ImaLinkTotalNeRxNumFailures_Type()
)
imaLinkTotalNeRxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalNeRxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalNeRxNumFailures.setReference("ATM Forum IMA v1.1, (R-135) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalNeRxNumFailures.setDescription("The number of times a near-end receive failure alarm condition has been entered on this link (i.e., LIF, LODS, RFI-IMA, Mis-Connected, or some form of implementation specific receive fault) in the previous 24 hour interval. Invalid 15 minute intervals count as 0.")
_ImaLinkTotalFeTxNumFailures_Type = Gauge32
_ImaLinkTotalFeTxNumFailures_Object = MibTableColumn
imaLinkTotalFeTxNumFailures = _ImaLinkTotalFeTxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 13),
    _ImaLinkTotalFeTxNumFailures_Type()
)
imaLinkTotalFeTxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalFeTxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalFeTxNumFailures.setReference("ATM Forum IMA v1.1, (O-21) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalFeTxNumFailures.setDescription("The number of times a far-end transmit failure alarm condition has been entered on this link (i.e., Tx-Unusable-FE) in the previous 24 hour interval. Invalid 15 minute intervals count as 0. This is an optional attribute.")
_ImaLinkTotalFeRxNumFailures_Type = Gauge32
_ImaLinkTotalFeRxNumFailures_Object = MibTableColumn
imaLinkTotalFeRxNumFailures = _ImaLinkTotalFeRxNumFailures_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 14),
    _ImaLinkTotalFeRxNumFailures_Type()
)
imaLinkTotalFeRxNumFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalFeRxNumFailures.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalFeRxNumFailures.setReference("ATM Forum IMA v1.1, (O-22) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalFeRxNumFailures.setDescription("The number of times a far-end receive failure alarm condition has been entered on this link (i.e., Rx-Unusable-FE) in the previous 24 hour interval. Invalid 15 minute intervals count as 0. This is an optional attribute.")
_ImaLinkTotalTxStuffs_Type = Gauge32
_ImaLinkTotalTxStuffs_Object = MibTableColumn
imaLinkTotalTxStuffs = _ImaLinkTotalTxStuffs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 15),
    _ImaLinkTotalTxStuffs_Type()
)
imaLinkTotalTxStuffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalTxStuffs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalTxStuffs.setReference("ATM Forum IMA v1.1, (O-23) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalTxStuffs.setDescription("Count of stuff events inserted in the transmit direction in the previous 24 hour interval. Invalid 15 minute intervals count as 0. This is an optional attribute.")
_ImaLinkTotalRxStuffs_Type = Gauge32
_ImaLinkTotalRxStuffs_Object = MibTableColumn
imaLinkTotalRxStuffs = _ImaLinkTotalRxStuffs_Object(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 1, 12, 1, 16),
    _ImaLinkTotalRxStuffs_Type()
)
imaLinkTotalRxStuffs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    imaLinkTotalRxStuffs.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkTotalRxStuffs.setReference("ATM Forum IMA v1.1, (O-24) and (O-27) in Section 12.2.2.2 on page 77")
if mibBuilder.loadTexts:
    imaLinkTotalRxStuffs.setDescription("Count of stuff events detected in the receive direction in the previous 24 hour interval. Invalid 15 minute intervals count as 0. This is an optional attribute.")
_AtmfImaMibTraps_ObjectIdentity = ObjectIdentity
atmfImaMibTraps = _AtmfImaMibTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 2)
)
_AtmfImaMibTrapPrefix_ObjectIdentity = ObjectIdentity
atmfImaMibTrapPrefix = _AtmfImaMibTrapPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 2, 0)
)
_AtmfImaMibConformance_ObjectIdentity = ObjectIdentity
atmfImaMibConformance = _AtmfImaMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3)
)
_AtmfImaMibGroups_ObjectIdentity = ObjectIdentity
atmfImaMibGroups = _AtmfImaMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 1)
)
_AtmfImaMibCompliances_ObjectIdentity = ObjectIdentity
atmfImaMibCompliances = _AtmfImaMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 2)
)

# Managed Objects groups

imaGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 1, 1)
)
imaGroupGroup.setObjects(
      *(("IMA-MIB", "imaGroupNumber"),
        ("IMA-MIB", "imaGroupRowStatus"),
        ("IMA-MIB", "imaGroupIfIndex"),
        ("IMA-MIB", "imaGroupNeState"),
        ("IMA-MIB", "imaGroupFeState"),
        ("IMA-MIB", "imaGroupFailureStatus"),
        ("IMA-MIB", "imaGroupSymmetry"),
        ("IMA-MIB", "imaGroupMinNumTxLinks"),
        ("IMA-MIB", "imaGroupMinNumRxLinks"),
        ("IMA-MIB", "imaGroupNeTxClkMode"),
        ("IMA-MIB", "imaGroupFeTxClkMode"),
        ("IMA-MIB", "imaGroupTxTimingRefLink"),
        ("IMA-MIB", "imaGroupRxTimingRefLink"),
        ("IMA-MIB", "imaGroupLastChange"),
        ("IMA-MIB", "imaGroupTxImaId"),
        ("IMA-MIB", "imaGroupRxImaId"),
        ("IMA-MIB", "imaGroupTxFrameLength"),
        ("IMA-MIB", "imaGroupRxFrameLength"),
        ("IMA-MIB", "imaGroupDiffDelayMax"),
        ("IMA-MIB", "imaGroupLeastDelayLink"),
        ("IMA-MIB", "imaGroupDiffDelayMaxObs"),
        ("IMA-MIB", "imaGroupAlphaValue"),
        ("IMA-MIB", "imaGroupBetaValue"),
        ("IMA-MIB", "imaGroupGammaValue"),
        ("IMA-MIB", "imaGroupRunningSecs"),
        ("IMA-MIB", "imaGroupUnavailSecs"),
        ("IMA-MIB", "imaGroupNeNumFailures"),
        ("IMA-MIB", "imaGroupFeNumFailures"),
        ("IMA-MIB", "imaGroupTxAvailCellRate"),
        ("IMA-MIB", "imaGroupRxAvailCellRate"),
        ("IMA-MIB", "imaGroupNumTxCfgLinks"),
        ("IMA-MIB", "imaGroupNumRxCfgLinks"),
        ("IMA-MIB", "imaGroupNumTxActLinks"),
        ("IMA-MIB", "imaGroupNumRxActLinks"),
        ("IMA-MIB", "imaGroupTxOamLabelValue"),
        ("IMA-MIB", "imaGroupRxOamLabelValue"))
)
if mibBuilder.loadTexts:
    imaGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupGroup.setDescription("A set of objects providing configuration and status information for an IMA group definition.")

imaLinkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 1, 2)
)
imaLinkGroup.setObjects(
      *(("IMA-MIB", "imaLinkRowStatus"),
        ("IMA-MIB", "imaLinkGroupIndex"),
        ("IMA-MIB", "imaLinkNeTxState"),
        ("IMA-MIB", "imaLinkNeRxState"),
        ("IMA-MIB", "imaLinkFeTxState"),
        ("IMA-MIB", "imaLinkFeRxState"),
        ("IMA-MIB", "imaLinkNeRxFailureStatus"),
        ("IMA-MIB", "imaLinkFeRxFailureStatus"),
        ("IMA-MIB", "imaLinkTxLid"),
        ("IMA-MIB", "imaLinkRxLid"),
        ("IMA-MIB", "imaLinkRelDelay"),
        ("IMA-MIB", "imaLinkImaViolations"),
        ("IMA-MIB", "imaLinkOifAnomalies"),
        ("IMA-MIB", "imaLinkNeSevErroredSecs"),
        ("IMA-MIB", "imaLinkFeSevErroredSecs"),
        ("IMA-MIB", "imaLinkNeUnavailSecs"),
        ("IMA-MIB", "imaLinkFeUnavailSecs"),
        ("IMA-MIB", "imaLinkNeTxUnusableSecs"),
        ("IMA-MIB", "imaLinkNeRxUnusableSecs"),
        ("IMA-MIB", "imaLinkFeTxUnusableSecs"),
        ("IMA-MIB", "imaLinkFeRxUnusableSecs"),
        ("IMA-MIB", "imaLinkNeTxNumFailures"),
        ("IMA-MIB", "imaLinkNeRxNumFailures"),
        ("IMA-MIB", "imaLinkFeTxNumFailures"),
        ("IMA-MIB", "imaLinkFeRxNumFailures"),
        ("IMA-MIB", "imaLinkTxStuffs"),
        ("IMA-MIB", "imaLinkRxStuffs"))
)
if mibBuilder.loadTexts:
    imaLinkGroup.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkGroup.setDescription("A set of objects providing status information for an IMA link.")

imaGroupMappingTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 1, 3)
)
imaGroupMappingTableGroup.setObjects(
    ("IMA-MIB", "imaGroupMappingIndex")
)
if mibBuilder.loadTexts:
    imaGroupMappingTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupMappingTableGroup.setDescription("A table mapping the 'ifIndex' values of 'imaGroupIfIndex' to the 'imaGroupIndex' values of the corresponding IMA group.")

imaTestPatternGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 1, 4)
)
imaTestPatternGroup.setObjects(
      *(("IMA-MIB", "imaGroupTestLinkIfIndex"),
        ("IMA-MIB", "imaGroupTestPattern"),
        ("IMA-MIB", "imaGroupTestProcStatus"),
        ("IMA-MIB", "imaLinkRxTestPattern"),
        ("IMA-MIB", "imaLinkTestProcStatus"))
)
if mibBuilder.loadTexts:
    imaTestPatternGroup.setStatus("current")
if mibBuilder.loadTexts:
    imaTestPatternGroup.setDescription("Objects in the imaGroupTable and imaLinkTable which control and report on the Test Pattern Procedure. These objects must be implemented if the IMA Test Pattern Procedure is supported.")

imaAlarmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 1, 5)
)
imaAlarmGroup.setObjects(
      *(("IMA-MIB", "imaAlarmStatus"),
        ("IMA-MIB", "imaAlarmType"))
)
if mibBuilder.loadTexts:
    imaAlarmGroup.setStatus("current")
if mibBuilder.loadTexts:
    imaAlarmGroup.setDescription("Objects used in the imaFailureAlarm notification.")

imaGroupIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 1, 6)
)
imaGroupIntervalGroup.setObjects(
      *(("IMA-MIB", "imaGroupValidIntervals"),
        ("IMA-MIB", "imaGroupInvalidIntervals"),
        ("IMA-MIB", "imaGroupTimeElapsed"),
        ("IMA-MIB", "imaGroupCurrentUnavailSecs"),
        ("IMA-MIB", "imaGroupCurrentNeNumFailures"),
        ("IMA-MIB", "imaGroupCurrentFeNumFailures"),
        ("IMA-MIB", "imaGroupIntervalUnavailSecs"),
        ("IMA-MIB", "imaGroupIntervalNeNumFailures"),
        ("IMA-MIB", "imaGroupIntervalFeNumFailures"),
        ("IMA-MIB", "imaGroupTotalUnavailSecs"),
        ("IMA-MIB", "imaGroupTotalNeNumFailures"),
        ("IMA-MIB", "imaGroupTotalFeNumFailures"))
)
if mibBuilder.loadTexts:
    imaGroupIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    imaGroupIntervalGroup.setDescription("Objects containing interval statistics for an IMA group.")

imaLinkIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 1, 7)
)
imaLinkIntervalGroup.setObjects(
      *(("IMA-MIB", "imaLinkValidIntervals"),
        ("IMA-MIB", "imaLinkInvalidIntervals"),
        ("IMA-MIB", "imaLinkTimeElapsed"),
        ("IMA-MIB", "imaLinkCurrentImaViolations"),
        ("IMA-MIB", "imaLinkCurrentOifAnomalies"),
        ("IMA-MIB", "imaLinkCurrentNeSevErroredSecs"),
        ("IMA-MIB", "imaLinkCurrentFeSevErroredSecs"),
        ("IMA-MIB", "imaLinkCurrentNeUnavailSecs"),
        ("IMA-MIB", "imaLinkCurrentFeUnavailSecs"),
        ("IMA-MIB", "imaLinkCurrentNeTxUnusableSecs"),
        ("IMA-MIB", "imaLinkCurrentNeRxUnusableSecs"),
        ("IMA-MIB", "imaLinkCurrentFeTxUnusableSecs"),
        ("IMA-MIB", "imaLinkCurrentFeRxUnusableSecs"),
        ("IMA-MIB", "imaLinkCurrentNeTxNumFailures"),
        ("IMA-MIB", "imaLinkCurrentNeRxNumFailures"),
        ("IMA-MIB", "imaLinkCurrentFeTxNumFailures"),
        ("IMA-MIB", "imaLinkCurrentFeRxNumFailures"),
        ("IMA-MIB", "imaLinkCurrentTxStuffs"),
        ("IMA-MIB", "imaLinkCurrentRxStuffs"),
        ("IMA-MIB", "imaLinkIntervalImaViolations"),
        ("IMA-MIB", "imaLinkIntervalOifAnomalies"),
        ("IMA-MIB", "imaLinkIntervalNeSevErroredSecs"),
        ("IMA-MIB", "imaLinkIntervalFeSevErroredSecs"),
        ("IMA-MIB", "imaLinkIntervalNeUnavailSecs"),
        ("IMA-MIB", "imaLinkIntervalFeUnavailSecs"),
        ("IMA-MIB", "imaLinkIntervalNeTxUnusableSecs"),
        ("IMA-MIB", "imaLinkIntervalNeRxUnusableSecs"),
        ("IMA-MIB", "imaLinkIntervalFeTxUnusableSecs"),
        ("IMA-MIB", "imaLinkIntervalFeRxUnusableSecs"),
        ("IMA-MIB", "imaLinkIntervalNeTxNumFailures"),
        ("IMA-MIB", "imaLinkIntervalNeRxNumFailures"),
        ("IMA-MIB", "imaLinkIntervalFeTxNumFailures"),
        ("IMA-MIB", "imaLinkIntervalFeRxNumFailures"),
        ("IMA-MIB", "imaLinkIntervalTxStuffs"),
        ("IMA-MIB", "imaLinkIntervalRxStuffs"),
        ("IMA-MIB", "imaLinkTotalImaViolations"),
        ("IMA-MIB", "imaLinkTotalOifAnomalies"),
        ("IMA-MIB", "imaLinkTotalNeSevErroredSecs"),
        ("IMA-MIB", "imaLinkTotalFeSevErroredSecs"),
        ("IMA-MIB", "imaLinkTotalNeUnavailSecs"),
        ("IMA-MIB", "imaLinkTotalFeUnavailSecs"),
        ("IMA-MIB", "imaLinkTotalNeTxUnusableSecs"),
        ("IMA-MIB", "imaLinkTotalNeRxUnusableSecs"),
        ("IMA-MIB", "imaLinkTotalFeTxUnusableSecs"),
        ("IMA-MIB", "imaLinkTotalFeRxUnusableSecs"),
        ("IMA-MIB", "imaLinkTotalNeTxNumFailures"),
        ("IMA-MIB", "imaLinkTotalNeRxNumFailures"),
        ("IMA-MIB", "imaLinkTotalFeTxNumFailures"),
        ("IMA-MIB", "imaLinkTotalFeRxNumFailures"),
        ("IMA-MIB", "imaLinkTotalTxStuffs"),
        ("IMA-MIB", "imaLinkTotalRxStuffs"))
)
if mibBuilder.loadTexts:
    imaLinkIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    imaLinkIntervalGroup.setDescription("Objects containing interval statistics for an IMA link.")


# Notification objects

imaFailureAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 2, 0, 1)
)
imaFailureAlarm.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("IMA-MIB", "imaAlarmStatus"),
        ("IMA-MIB", "imaAlarmType"))
)
if mibBuilder.loadTexts:
    imaFailureAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    imaFailureAlarm.setDescription("The imaFailureAlarm provides a method for an agent implementing IMA to notify an NMS of an alarm condition.")


# Notifications groups

imaNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 1, 8)
)
imaNotificationsGroup.setObjects(
    ("IMA-MIB", "imaFailureAlarm")
)
if mibBuilder.loadTexts:
    imaNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    imaNotificationsGroup.setDescription("Notifications that must be implemented for IMA groups and links.")


# Agent capabilities


# Module compliance

atmfImaMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 353, 5, 7, 1, 3, 2, 1)
)
atmfImaMibCompliance.setObjects(
      *(("IMA-MIB", "imaGroupGroup"),
        ("IMA-MIB", "imaLinkGroup"),
        ("IMA-MIB", "imaGroupMappingTableGroup"),
        ("IMA-MIB", "imaAlarmGroup"),
        ("IMA-MIB", "imaTestPatternGroup"),
        ("IMA-MIB", "imaGroupIntervalGroup"),
        ("IMA-MIB", "imaLinkIntervalGroup"))
)
if mibBuilder.loadTexts:
    atmfImaMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    atmfImaMibCompliance.setDescription("The compliance statement for network elements implementing ATM Forum Inverse Multiplexing for ATM (IMA) interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IMA-MIB",
    **{"MilliSeconds": MilliSeconds,
       "ImaGroupState": ImaGroupState,
       "ImaGroupFailureStatus": ImaGroupFailureStatus,
       "ImaAlarmStatus": ImaAlarmStatus,
       "ImaAlarmType": ImaAlarmType,
       "ImaGroupTxClkMode": ImaGroupTxClkMode,
       "ImaGroupSymmetry": ImaGroupSymmetry,
       "ImaFrameLength": ImaFrameLength,
       "ImaLinkState": ImaLinkState,
       "ImaLinkFailureStatus": ImaLinkFailureStatus,
       "ImaTestProcStatus": ImaTestProcStatus,
       "atmForum": atmForum,
       "atmForumNetworkManagement": atmForumNetworkManagement,
       "atmfIma": atmfIma,
       "atmfImaMib": atmfImaMib,
       "atmfImaMibObjects": atmfImaMibObjects,
       "imaGroupNumber": imaGroupNumber,
       "imaGroupTable": imaGroupTable,
       "imaGroupEntry": imaGroupEntry,
       "imaGroupIndex": imaGroupIndex,
       "imaGroupRowStatus": imaGroupRowStatus,
       "imaGroupIfIndex": imaGroupIfIndex,
       "imaGroupNeState": imaGroupNeState,
       "imaGroupFeState": imaGroupFeState,
       "imaGroupFailureStatus": imaGroupFailureStatus,
       "imaGroupSymmetry": imaGroupSymmetry,
       "imaGroupMinNumTxLinks": imaGroupMinNumTxLinks,
       "imaGroupMinNumRxLinks": imaGroupMinNumRxLinks,
       "imaGroupNeTxClkMode": imaGroupNeTxClkMode,
       "imaGroupFeTxClkMode": imaGroupFeTxClkMode,
       "imaGroupTxTimingRefLink": imaGroupTxTimingRefLink,
       "imaGroupRxTimingRefLink": imaGroupRxTimingRefLink,
       "imaGroupLastChange": imaGroupLastChange,
       "imaGroupTxImaId": imaGroupTxImaId,
       "imaGroupRxImaId": imaGroupRxImaId,
       "imaGroupTxFrameLength": imaGroupTxFrameLength,
       "imaGroupRxFrameLength": imaGroupRxFrameLength,
       "imaGroupDiffDelayMax": imaGroupDiffDelayMax,
       "imaGroupLeastDelayLink": imaGroupLeastDelayLink,
       "imaGroupDiffDelayMaxObs": imaGroupDiffDelayMaxObs,
       "imaGroupAlphaValue": imaGroupAlphaValue,
       "imaGroupBetaValue": imaGroupBetaValue,
       "imaGroupGammaValue": imaGroupGammaValue,
       "imaGroupRunningSecs": imaGroupRunningSecs,
       "imaGroupUnavailSecs": imaGroupUnavailSecs,
       "imaGroupNeNumFailures": imaGroupNeNumFailures,
       "imaGroupFeNumFailures": imaGroupFeNumFailures,
       "imaGroupTxAvailCellRate": imaGroupTxAvailCellRate,
       "imaGroupRxAvailCellRate": imaGroupRxAvailCellRate,
       "imaGroupNumTxCfgLinks": imaGroupNumTxCfgLinks,
       "imaGroupNumRxCfgLinks": imaGroupNumRxCfgLinks,
       "imaGroupNumTxActLinks": imaGroupNumTxActLinks,
       "imaGroupNumRxActLinks": imaGroupNumRxActLinks,
       "imaGroupTestLinkIfIndex": imaGroupTestLinkIfIndex,
       "imaGroupTestPattern": imaGroupTestPattern,
       "imaGroupTestProcStatus": imaGroupTestProcStatus,
       "imaGroupValidIntervals": imaGroupValidIntervals,
       "imaGroupInvalidIntervals": imaGroupInvalidIntervals,
       "imaGroupTimeElapsed": imaGroupTimeElapsed,
       "imaGroupTxOamLabelValue": imaGroupTxOamLabelValue,
       "imaGroupRxOamLabelValue": imaGroupRxOamLabelValue,
       "imaGroupMappingTable": imaGroupMappingTable,
       "imaGroupMappingEntry": imaGroupMappingEntry,
       "imaGroupMappingIndex": imaGroupMappingIndex,
       "imaLinkTable": imaLinkTable,
       "imaLinkEntry": imaLinkEntry,
       "imaLinkIfIndex": imaLinkIfIndex,
       "imaLinkRowStatus": imaLinkRowStatus,
       "imaLinkGroupIndex": imaLinkGroupIndex,
       "imaLinkNeTxState": imaLinkNeTxState,
       "imaLinkNeRxState": imaLinkNeRxState,
       "imaLinkFeTxState": imaLinkFeTxState,
       "imaLinkFeRxState": imaLinkFeRxState,
       "imaLinkNeRxFailureStatus": imaLinkNeRxFailureStatus,
       "imaLinkFeRxFailureStatus": imaLinkFeRxFailureStatus,
       "imaLinkTxLid": imaLinkTxLid,
       "imaLinkRxLid": imaLinkRxLid,
       "imaLinkRelDelay": imaLinkRelDelay,
       "imaLinkImaViolations": imaLinkImaViolations,
       "imaLinkOifAnomalies": imaLinkOifAnomalies,
       "imaLinkNeSevErroredSecs": imaLinkNeSevErroredSecs,
       "imaLinkFeSevErroredSecs": imaLinkFeSevErroredSecs,
       "imaLinkNeUnavailSecs": imaLinkNeUnavailSecs,
       "imaLinkFeUnavailSecs": imaLinkFeUnavailSecs,
       "imaLinkNeTxUnusableSecs": imaLinkNeTxUnusableSecs,
       "imaLinkNeRxUnusableSecs": imaLinkNeRxUnusableSecs,
       "imaLinkFeTxUnusableSecs": imaLinkFeTxUnusableSecs,
       "imaLinkFeRxUnusableSecs": imaLinkFeRxUnusableSecs,
       "imaLinkNeTxNumFailures": imaLinkNeTxNumFailures,
       "imaLinkNeRxNumFailures": imaLinkNeRxNumFailures,
       "imaLinkFeTxNumFailures": imaLinkFeTxNumFailures,
       "imaLinkFeRxNumFailures": imaLinkFeRxNumFailures,
       "imaLinkTxStuffs": imaLinkTxStuffs,
       "imaLinkRxStuffs": imaLinkRxStuffs,
       "imaLinkRxTestPattern": imaLinkRxTestPattern,
       "imaLinkTestProcStatus": imaLinkTestProcStatus,
       "imaLinkValidIntervals": imaLinkValidIntervals,
       "imaLinkInvalidIntervals": imaLinkInvalidIntervals,
       "imaLinkTimeElapsed": imaLinkTimeElapsed,
       "imaAlarmStatus": imaAlarmStatus,
       "imaAlarmType": imaAlarmType,
       "imaGroupCurrentTable": imaGroupCurrentTable,
       "imaGroupCurrentEntry": imaGroupCurrentEntry,
       "imaGroupCurrentUnavailSecs": imaGroupCurrentUnavailSecs,
       "imaGroupCurrentNeNumFailures": imaGroupCurrentNeNumFailures,
       "imaGroupCurrentFeNumFailures": imaGroupCurrentFeNumFailures,
       "imaGroupIntervalTable": imaGroupIntervalTable,
       "imaGroupIntervalEntry": imaGroupIntervalEntry,
       "imaGroupIntervalNumber": imaGroupIntervalNumber,
       "imaGroupIntervalUnavailSecs": imaGroupIntervalUnavailSecs,
       "imaGroupIntervalNeNumFailures": imaGroupIntervalNeNumFailures,
       "imaGroupIntervalFeNumFailures": imaGroupIntervalFeNumFailures,
       "imaGroupTotalTable": imaGroupTotalTable,
       "imaGroupTotalEntry": imaGroupTotalEntry,
       "imaGroupTotalUnavailSecs": imaGroupTotalUnavailSecs,
       "imaGroupTotalNeNumFailures": imaGroupTotalNeNumFailures,
       "imaGroupTotalFeNumFailures": imaGroupTotalFeNumFailures,
       "imaLinkCurrentTable": imaLinkCurrentTable,
       "imaLinkCurrentEntry": imaLinkCurrentEntry,
       "imaLinkCurrentImaViolations": imaLinkCurrentImaViolations,
       "imaLinkCurrentOifAnomalies": imaLinkCurrentOifAnomalies,
       "imaLinkCurrentNeSevErroredSecs": imaLinkCurrentNeSevErroredSecs,
       "imaLinkCurrentFeSevErroredSecs": imaLinkCurrentFeSevErroredSecs,
       "imaLinkCurrentNeUnavailSecs": imaLinkCurrentNeUnavailSecs,
       "imaLinkCurrentFeUnavailSecs": imaLinkCurrentFeUnavailSecs,
       "imaLinkCurrentNeTxUnusableSecs": imaLinkCurrentNeTxUnusableSecs,
       "imaLinkCurrentNeRxUnusableSecs": imaLinkCurrentNeRxUnusableSecs,
       "imaLinkCurrentFeTxUnusableSecs": imaLinkCurrentFeTxUnusableSecs,
       "imaLinkCurrentFeRxUnusableSecs": imaLinkCurrentFeRxUnusableSecs,
       "imaLinkCurrentNeTxNumFailures": imaLinkCurrentNeTxNumFailures,
       "imaLinkCurrentNeRxNumFailures": imaLinkCurrentNeRxNumFailures,
       "imaLinkCurrentFeTxNumFailures": imaLinkCurrentFeTxNumFailures,
       "imaLinkCurrentFeRxNumFailures": imaLinkCurrentFeRxNumFailures,
       "imaLinkCurrentTxStuffs": imaLinkCurrentTxStuffs,
       "imaLinkCurrentRxStuffs": imaLinkCurrentRxStuffs,
       "imaLinkIntervalTable": imaLinkIntervalTable,
       "imaLinkIntervalEntry": imaLinkIntervalEntry,
       "imaLinkIntervalNumber": imaLinkIntervalNumber,
       "imaLinkIntervalImaViolations": imaLinkIntervalImaViolations,
       "imaLinkIntervalOifAnomalies": imaLinkIntervalOifAnomalies,
       "imaLinkIntervalNeSevErroredSecs": imaLinkIntervalNeSevErroredSecs,
       "imaLinkIntervalFeSevErroredSecs": imaLinkIntervalFeSevErroredSecs,
       "imaLinkIntervalNeUnavailSecs": imaLinkIntervalNeUnavailSecs,
       "imaLinkIntervalFeUnavailSecs": imaLinkIntervalFeUnavailSecs,
       "imaLinkIntervalNeTxUnusableSecs": imaLinkIntervalNeTxUnusableSecs,
       "imaLinkIntervalNeRxUnusableSecs": imaLinkIntervalNeRxUnusableSecs,
       "imaLinkIntervalFeTxUnusableSecs": imaLinkIntervalFeTxUnusableSecs,
       "imaLinkIntervalFeRxUnusableSecs": imaLinkIntervalFeRxUnusableSecs,
       "imaLinkIntervalNeTxNumFailures": imaLinkIntervalNeTxNumFailures,
       "imaLinkIntervalNeRxNumFailures": imaLinkIntervalNeRxNumFailures,
       "imaLinkIntervalFeTxNumFailures": imaLinkIntervalFeTxNumFailures,
       "imaLinkIntervalFeRxNumFailures": imaLinkIntervalFeRxNumFailures,
       "imaLinkIntervalTxStuffs": imaLinkIntervalTxStuffs,
       "imaLinkIntervalRxStuffs": imaLinkIntervalRxStuffs,
       "imaLinkTotalTable": imaLinkTotalTable,
       "imaLinkTotalEntry": imaLinkTotalEntry,
       "imaLinkTotalImaViolations": imaLinkTotalImaViolations,
       "imaLinkTotalOifAnomalies": imaLinkTotalOifAnomalies,
       "imaLinkTotalNeSevErroredSecs": imaLinkTotalNeSevErroredSecs,
       "imaLinkTotalFeSevErroredSecs": imaLinkTotalFeSevErroredSecs,
       "imaLinkTotalNeUnavailSecs": imaLinkTotalNeUnavailSecs,
       "imaLinkTotalFeUnavailSecs": imaLinkTotalFeUnavailSecs,
       "imaLinkTotalNeTxUnusableSecs": imaLinkTotalNeTxUnusableSecs,
       "imaLinkTotalNeRxUnusableSecs": imaLinkTotalNeRxUnusableSecs,
       "imaLinkTotalFeTxUnusableSecs": imaLinkTotalFeTxUnusableSecs,
       "imaLinkTotalFeRxUnusableSecs": imaLinkTotalFeRxUnusableSecs,
       "imaLinkTotalNeTxNumFailures": imaLinkTotalNeTxNumFailures,
       "imaLinkTotalNeRxNumFailures": imaLinkTotalNeRxNumFailures,
       "imaLinkTotalFeTxNumFailures": imaLinkTotalFeTxNumFailures,
       "imaLinkTotalFeRxNumFailures": imaLinkTotalFeRxNumFailures,
       "imaLinkTotalTxStuffs": imaLinkTotalTxStuffs,
       "imaLinkTotalRxStuffs": imaLinkTotalRxStuffs,
       "atmfImaMibTraps": atmfImaMibTraps,
       "atmfImaMibTrapPrefix": atmfImaMibTrapPrefix,
       "imaFailureAlarm": imaFailureAlarm,
       "atmfImaMibConformance": atmfImaMibConformance,
       "atmfImaMibGroups": atmfImaMibGroups,
       "imaGroupGroup": imaGroupGroup,
       "imaLinkGroup": imaLinkGroup,
       "imaGroupMappingTableGroup": imaGroupMappingTableGroup,
       "imaTestPatternGroup": imaTestPatternGroup,
       "imaAlarmGroup": imaAlarmGroup,
       "imaGroupIntervalGroup": imaGroupIntervalGroup,
       "imaLinkIntervalGroup": imaLinkIntervalGroup,
       "imaNotificationsGroup": imaNotificationsGroup,
       "atmfImaMibCompliances": atmfImaMibCompliances,
       "atmfImaMibCompliance": atmfImaMibCompliance}
)
