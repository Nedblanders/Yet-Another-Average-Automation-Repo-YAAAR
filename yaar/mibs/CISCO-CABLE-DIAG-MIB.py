# SNMP MIB module (CISCO-CABLE-DIAG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CABLE-DIAG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:45 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCableDiagMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 390)
)
if mibBuilder.loadTexts:
    ciscoCableDiagMIB.setRevisions(
        ("2004-09-13 00:00",
         "2004-01-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCableDiagMIB.setLastUpdated("200409130000Z")
if mibBuilder.loadTexts:
    ciscoCableDiagMIB.setOrganization("Cisco Systems Inc. ")
if mibBuilder.loadTexts:
    ciscoCableDiagMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCableDiagMIB.setDescription("This MIB module defines objects for managing cable diagnostic test capabilites supported by the Cisco devices. Cable diagnostic tests are tests intended to exercise the functional integrity of the cable attached to a physical interface. Examples of cable diagnostic test methods are: PRBS (Pesudo Random Binary Sequence), TDR (Time Domain reflectometery), etc..")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCableDiagMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCableDiagMIBNotifs = _CiscoCableDiagMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 0)
)
_CiscoCableDiagMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCableDiagMIBObjects = _CiscoCableDiagMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1)
)
_CcdPrbsObjects_ObjectIdentity = ObjectIdentity
ccdPrbsObjects = _CcdPrbsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 1)
)
_CcdPrbsIfTable_Object = MibTable
ccdPrbsIfTable = _CcdPrbsIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ccdPrbsIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccdPrbsIfTable.setDescription("A table containing information about PRBS (Pesudo Random Binary Sequence) test on the device's interfaces. An entry appears in this table for each interface which is capable to run PRBS test.")
_CcdPrbsIfEntry_Object = MibTableRow
ccdPrbsIfEntry = _CcdPrbsIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 1, 1, 1)
)
ccdPrbsIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ccdPrbsIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccdPrbsIfEntry.setDescription("An entry in the ccdPrbsIfTable, containing the information about PRBS test on an interface.")


class _CcdPrbsIfAction_Type(Integer32):
    """Custom type ccdPrbsIfAction based on Integer32"""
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
        *(("start", 1),
          ("stop", 2),
          ("errorReset", 3),
          ("running", 4),
          ("notRunning", 5))
    )


_CcdPrbsIfAction_Type.__name__ = "Integer32"
_CcdPrbsIfAction_Object = MibTableColumn
ccdPrbsIfAction = _CcdPrbsIfAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 1, 1, 1, 1),
    _CcdPrbsIfAction_Type()
)
ccdPrbsIfAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccdPrbsIfAction.setStatus("current")
if mibBuilder.loadTexts:
    ccdPrbsIfAction.setDescription("Indicates the PRBS test action to be executed on the interface and whether the test is currently running or not. 'start' -- start the PRBS test on the interface. 'stop' -- stop the PRBS test on the interface. 'errorReset' -- reset the object value of ccdPrbsIfTestErrors to zero on the interface. 'running' -- the PRBS test is currently running on the interface. This value is a read-only value and can not be set on the interface. 'notRunning' -- the PRBS test is currently not running on the interface. This value is a read-only value and can not be set on the interface.")


class _CcdPrbsIfActionStatus_Type(Integer32):
    """Custom type ccdPrbsIfActionStatus based on Integer32"""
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
        *(("succeeded", 1),
          ("failedDueToUnknownReason", 2),
          ("failedDueToResourceUnavailable", 3),
          ("failedDueToInternalError", 4),
          ("failedDueToTestAlreadyStarted", 5),
          ("failedDueToTestAlreadyStopped", 6),
          ("failedDueToInterfaceDisabled", 7))
    )


_CcdPrbsIfActionStatus_Type.__name__ = "Integer32"
_CcdPrbsIfActionStatus_Object = MibTableColumn
ccdPrbsIfActionStatus = _CcdPrbsIfActionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 1, 1, 1, 2),
    _CcdPrbsIfActionStatus_Type()
)
ccdPrbsIfActionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdPrbsIfActionStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccdPrbsIfActionStatus.setDescription("Indicates the status of the last PRBS test action set on the interface.")
_CcdPrbsIfTestErrors_Type = Gauge32
_CcdPrbsIfTestErrors_Object = MibTableColumn
ccdPrbsIfTestErrors = _CcdPrbsIfTestErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 1, 1, 1, 3),
    _CcdPrbsIfTestErrors_Type()
)
ccdPrbsIfTestErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdPrbsIfTestErrors.setStatus("current")
if mibBuilder.loadTexts:
    ccdPrbsIfTestErrors.setDescription("Indicates the number of errors which occurred during the current or most recent running of a test. This Gauge is reset to zero each time a test starts (e.g., when ccdPrbsIfAction is set to 'start') or each time ccdPrbsIfAction is set to 'errorReset' on an interface. If and when an instance of ccdPrbsIfTestErrors reaches its maximum value as indicated by the corresponding instance of ccdPrbsIfTestErrorsMaxValue, its value will be less or equal to the actual number of errors.")
_CcdPrbsIfTestErrorsResetTime_Type = TimeStamp
_CcdPrbsIfTestErrorsResetTime_Object = MibTableColumn
ccdPrbsIfTestErrorsResetTime = _CcdPrbsIfTestErrorsResetTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 1, 1, 1, 4),
    _CcdPrbsIfTestErrorsResetTime_Type()
)
ccdPrbsIfTestErrorsResetTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdPrbsIfTestErrorsResetTime.setStatus("current")
if mibBuilder.loadTexts:
    ccdPrbsIfTestErrorsResetTime.setDescription("Indicates the most recent time that the corresponding instance of ccdPrbsIfTestErrors is reset to zero. If the the corresponding instance of ccdPrbsIfTestErrors is never reset to zero, then the instance value for ccdPrbsIfTestErrorsResetTime will be zero.")
_CcdPrbsIfTestErrorsMaxValue_Type = Unsigned32
_CcdPrbsIfTestErrorsMaxValue_Object = MibTableColumn
ccdPrbsIfTestErrorsMaxValue = _CcdPrbsIfTestErrorsMaxValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 1, 1, 1, 5),
    _CcdPrbsIfTestErrorsMaxValue_Type()
)
ccdPrbsIfTestErrorsMaxValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdPrbsIfTestErrorsMaxValue.setStatus("current")
if mibBuilder.loadTexts:
    ccdPrbsIfTestErrorsMaxValue.setDescription("Indicates the maximum value of the corresponding instance of ccdPrbsIfTestErrors.")
_CcdTdrObjects_ObjectIdentity = ObjectIdentity
ccdTdrObjects = _CcdTdrObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2)
)
_CcdTdrIfTable_Object = MibTable
ccdTdrIfTable = _CcdTdrIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccdTdrIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfTable.setDescription("A table containing information about TDR (Time Domain Reflectometery) test on the device's interfaces. An entry appears in this table for each interface which is capable to run TDR test.")
_CcdTdrIfEntry_Object = MibTableRow
ccdTdrIfEntry = _CcdTdrIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 1, 1)
)
ccdTdrIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ccdTdrIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfEntry.setDescription("An entry in the ccdTdrIfTable, containing the information about TDR test on an interface.")


class _CcdTdrIfAction_Type(Integer32):
    """Custom type ccdTdrIfAction based on Integer32"""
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
        *(("start", 1),
          ("clear", 2),
          ("running", 3),
          ("notRunning", 4))
    )


_CcdTdrIfAction_Type.__name__ = "Integer32"
_CcdTdrIfAction_Object = MibTableColumn
ccdTdrIfAction = _CcdTdrIfAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 1, 1, 1),
    _CcdTdrIfAction_Type()
)
ccdTdrIfAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccdTdrIfAction.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfAction.setDescription("Indicates the TDR test action to be executed on the interface and whether the test is currently running or not. 'start' -- start the TDR test on the interface. 'clear' -- clear all the TDR test results on the interface. After this action is executed on an interface, the object value of ccdTdrIfResultValid for the corresponding interface will be false(2). 'running' -- the TDR test is currently running on the interface. This value is a read-only value and can not be set on the interface. 'notRunning' -- the TDR test is currently not running on the interface. This value is a read-only value and can not be set on the interface.")


class _CcdTdrIfActionStatus_Type(Integer32):
    """Custom type ccdTdrIfActionStatus based on Integer32"""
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
        *(("succeeded", 1),
          ("failedDueToUnknownReason", 2),
          ("failedDueToResourceUnavailable", 3),
          ("failedDueToInternalError", 4),
          ("failedDueToTestAlreadyRunning", 5),
          ("failedDueToInterfaceDisabled", 6))
    )


_CcdTdrIfActionStatus_Type.__name__ = "Integer32"
_CcdTdrIfActionStatus_Object = MibTableColumn
ccdTdrIfActionStatus = _CcdTdrIfActionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 1, 1, 2),
    _CcdTdrIfActionStatus_Type()
)
ccdTdrIfActionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfActionStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfActionStatus.setDescription("Indicates the status of the last TDR test action set on the interface.")
_CcdTdrIfLastTestTime_Type = TimeStamp
_CcdTdrIfLastTestTime_Object = MibTableColumn
ccdTdrIfLastTestTime = _CcdTdrIfLastTestTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 1, 1, 3),
    _CcdTdrIfLastTestTime_Type()
)
ccdTdrIfLastTestTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfLastTestTime.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfLastTestTime.setDescription("Indicates the timestamp when TDR test is last run on the interface. If TDR test is never run on an interface, then this object value will be zero.")
_CcdTdrIfResultValid_Type = TruthValue
_CcdTdrIfResultValid_Object = MibTableColumn
ccdTdrIfResultValid = _CcdTdrIfResultValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 1, 1, 4),
    _CcdTdrIfResultValid_Type()
)
ccdTdrIfResultValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfResultValid.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultValid.setDescription("Indicates whether the TDR test result on the interface is valid for the user to retrieve or not.")
_CcdTdrIfResultTable_Object = MibTable
ccdTdrIfResultTable = _CcdTdrIfResultTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ccdTdrIfResultTable.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultTable.setDescription("A table containing information about TDR test result on the device's interfaces. An entry appears in this table for each cable pair on an interface which has valid TDR test result, i.e., the value of ccdTdrIfResultValid for the interface is true(1).")
_CcdTdrIfResultEntry_Object = MibTableRow
ccdTdrIfResultEntry = _CcdTdrIfResultEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2, 1)
)
ccdTdrIfResultEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-DIAG-MIB", "ccdTdrIfResultPairIndex"),
)
if mibBuilder.loadTexts:
    ccdTdrIfResultEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultEntry.setDescription("An entry in the ccdTdrIfResultTable, containing the information about TDR test on an interface.")


class _CcdTdrIfResultPairIndex_Type(Integer32):
    """Custom type ccdTdrIfResultPairIndex based on Integer32"""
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
        *(("pair1to2", 1),
          ("pair3to6", 2),
          ("pair4to5", 3),
          ("pair7to8", 4))
    )


_CcdTdrIfResultPairIndex_Type.__name__ = "Integer32"
_CcdTdrIfResultPairIndex_Object = MibTableColumn
ccdTdrIfResultPairIndex = _CcdTdrIfResultPairIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2, 1, 1),
    _CcdTdrIfResultPairIndex_Type()
)
ccdTdrIfResultPairIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairIndex.setReference("IEEE 802.3-2002: Sections 40.8.1")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairIndex.setDescription("The local cable pair index. 'pair1to2' -- the pair with cable connectors 1 and 2. 'pair3to6' -- the pair with cable connectors 3 and 6. 'pair4to5' -- the pair with cable connectors 4 and 5. 'pair7to8' -- the pair with cable connectors 7 and 8.")


class _CcdTdrIfResultPairChannel_Type(Integer32):
    """Custom type ccdTdrIfResultPairChannel based on Integer32"""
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
          ("channelA", 2),
          ("channelB", 3),
          ("channelC", 4),
          ("channelD", 5))
    )


_CcdTdrIfResultPairChannel_Type.__name__ = "Integer32"
_CcdTdrIfResultPairChannel_Object = MibTableColumn
ccdTdrIfResultPairChannel = _CcdTdrIfResultPairChannel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2, 1, 2),
    _CcdTdrIfResultPairChannel_Type()
)
ccdTdrIfResultPairChannel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairChannel.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairChannel.setDescription("The channels that the cable pair is connected to. 'other' -- none of the following. 'channelA' -- channel A. 'channelB' -- channel B. 'channelC' -- channel C. 'channelD' -- channel D.")


class _CcdTdrIfResultPairLength_Type(Integer32):
    """Custom type ccdTdrIfResultPairLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CcdTdrIfResultPairLength_Type.__name__ = "Integer32"
_CcdTdrIfResultPairLength_Object = MibTableColumn
ccdTdrIfResultPairLength = _CcdTdrIfResultPairLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2, 1, 3),
    _CcdTdrIfResultPairLength_Type()
)
ccdTdrIfResultPairLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairLength.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairLength.setDescription("The length of the cable pair. A value of -1 indicates the length value is invalid. The unit of this value is indicated by ccdTdrIfResultPairLengthUnit of the same cable pair.")


class _CcdTdrIfResultPairLenAccuracy_Type(Integer32):
    """Custom type ccdTdrIfResultPairLenAccuracy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CcdTdrIfResultPairLenAccuracy_Type.__name__ = "Integer32"
_CcdTdrIfResultPairLenAccuracy_Object = MibTableColumn
ccdTdrIfResultPairLenAccuracy = _CcdTdrIfResultPairLenAccuracy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2, 1, 4),
    _CcdTdrIfResultPairLenAccuracy_Type()
)
ccdTdrIfResultPairLenAccuracy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairLenAccuracy.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairLenAccuracy.setDescription("The length accuracy of the cable pair. This value should be added to and deducted from the value of ccdTdrIfResultPairLength of the same cable pair to form the upper and lower range of the cable pair length. A value of -1 indicates the length accuracy value is invalid. The unit of this value is indicated by ccdTdrIfResultPairLengthUnit of the same cable pair. ")


class _CcdTdrIfResultPairDistToFault_Type(Integer32):
    """Custom type ccdTdrIfResultPairDistToFault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CcdTdrIfResultPairDistToFault_Type.__name__ = "Integer32"
_CcdTdrIfResultPairDistToFault_Object = MibTableColumn
ccdTdrIfResultPairDistToFault = _CcdTdrIfResultPairDistToFault_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2, 1, 5),
    _CcdTdrIfResultPairDistToFault_Type()
)
ccdTdrIfResultPairDistToFault.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairDistToFault.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairDistToFault.setDescription("The distance to the fault point of the cable pair. A value of -1 indicates this value is invalid. The unit of this value is indicated by ccdTdrIfResultPairLengthUnit of the same cable pair.")


class _CcdTdrIfResultPairDistAccuracy_Type(Integer32):
    """Custom type ccdTdrIfResultPairDistAccuracy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CcdTdrIfResultPairDistAccuracy_Type.__name__ = "Integer32"
_CcdTdrIfResultPairDistAccuracy_Object = MibTableColumn
ccdTdrIfResultPairDistAccuracy = _CcdTdrIfResultPairDistAccuracy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2, 1, 6),
    _CcdTdrIfResultPairDistAccuracy_Type()
)
ccdTdrIfResultPairDistAccuracy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairDistAccuracy.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairDistAccuracy.setDescription("The accuracy of the distance to the fault point for the cable pair. This value should be added to and deducted from the value of ccdTdrIfResultPairDistToFault of the same cable pair to form the upper and lower range of the distance to fault point for the cable pair. A value of -1 indicates this value is invalid. The unit of this value is indicated by ccdTdrIfResultPairLengthUnit of the same cable pair.")


class _CcdTdrIfResultPairLengthUnit_Type(Integer32):
    """Custom type ccdTdrIfResultPairLengthUnit based on Integer32"""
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
        *(("unknown", 1),
          ("meter", 2),
          ("centimeter", 3),
          ("kilometer", 4))
    )


_CcdTdrIfResultPairLengthUnit_Type.__name__ = "Integer32"
_CcdTdrIfResultPairLengthUnit_Object = MibTableColumn
ccdTdrIfResultPairLengthUnit = _CcdTdrIfResultPairLengthUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2, 1, 7),
    _CcdTdrIfResultPairLengthUnit_Type()
)
ccdTdrIfResultPairLengthUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairLengthUnit.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairLengthUnit.setDescription("The measurement unit on the length or the distance to fault point for the cable pair. 'unknown' -- none of the following. 'meter' -- the unit is meter. 'centimeter' -- the unit is centimeter. 'kilometer' -- the unit is kilometer.")


class _CcdTdrIfResultPairStatus_Type(Integer32):
    """Custom type ccdTdrIfResultPairStatus based on Integer32"""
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
        *(("unknown", 1),
          ("terminated", 2),
          ("notCompleted", 3),
          ("notSupported", 4),
          ("open", 5),
          ("shorted", 6),
          ("impedanceMismatch", 7),
          ("broken", 8),
          ("indeterminate", 9))
    )


_CcdTdrIfResultPairStatus_Type.__name__ = "Integer32"
_CcdTdrIfResultPairStatus_Object = MibTableColumn
ccdTdrIfResultPairStatus = _CcdTdrIfResultPairStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 1, 2, 2, 1, 8),
    _CcdTdrIfResultPairStatus_Type()
)
ccdTdrIfResultPairStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrIfResultPairStatus.setDescription("The status of the cable pair. 'unknown' -- none of the following. 'terminated' -- the pair is properly terminated at the remote end. 'notCompleted' -- the test on this pair is not completed. 'notSupported' -- the test on this pair is not supported. 'open' -- the pair is open. 'shorted' -- the pair is shorted. 'impedanceMismatch' -- the impedance of the pair is mismatched. 'broken' -- the pair is broken. 'indeterminate' -- the status of the pair is indeterminate.")
_CiscoCableDiagMIBConform_ObjectIdentity = ObjectIdentity
ciscoCableDiagMIBConform = _CiscoCableDiagMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 2)
)
_CiscoCableDiagMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCableDiagMIBCompliances = _CiscoCableDiagMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 2, 1)
)
_CiscoCableDiagMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCableDiagMIBGroups = _CiscoCableDiagMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 2, 2)
)

# Managed Objects groups

ccdPrbsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 2, 2, 1)
)
ccdPrbsGroup.setObjects(
      *(("CISCO-CABLE-DIAG-MIB", "ccdPrbsIfAction"),
        ("CISCO-CABLE-DIAG-MIB", "ccdPrbsIfActionStatus"),
        ("CISCO-CABLE-DIAG-MIB", "ccdPrbsIfTestErrors"),
        ("CISCO-CABLE-DIAG-MIB", "ccdPrbsIfTestErrorsResetTime"),
        ("CISCO-CABLE-DIAG-MIB", "ccdPrbsIfTestErrorsMaxValue"))
)
if mibBuilder.loadTexts:
    ccdPrbsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccdPrbsGroup.setDescription("A collection of managed objects to support PRBS cable diagnotic test on the interfaces of the device.")

ccdTdrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 2, 2, 2)
)
ccdTdrGroup.setObjects(
      *(("CISCO-CABLE-DIAG-MIB", "ccdTdrIfAction"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfActionStatus"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfLastTestTime"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfResultValid"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfResultPairChannel"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfResultPairLength"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfResultPairLenAccuracy"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfResultPairDistToFault"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfResultPairDistAccuracy"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfResultPairLengthUnit"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrIfResultPairStatus"))
)
if mibBuilder.loadTexts:
    ccdTdrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccdTdrGroup.setDescription("A collection of managed objects to support TDR cable diagnotic test on the interfaces of the device.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCableDiagMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 390, 2, 1, 1)
)
ciscoCableDiagMIBComplianceRev1.setObjects(
      *(("CISCO-CABLE-DIAG-MIB", "ccdPrbsGroup"),
        ("CISCO-CABLE-DIAG-MIB", "ccdTdrGroup"))
)
if mibBuilder.loadTexts:
    ciscoCableDiagMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCableDiagMIBComplianceRev1.setDescription("The compliance statement for SNMP entities that implement the CISCO-CABLE-DIAG-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CABLE-DIAG-MIB",
    **{"ciscoCableDiagMIB": ciscoCableDiagMIB,
       "ciscoCableDiagMIBNotifs": ciscoCableDiagMIBNotifs,
       "ciscoCableDiagMIBObjects": ciscoCableDiagMIBObjects,
       "ccdPrbsObjects": ccdPrbsObjects,
       "ccdPrbsIfTable": ccdPrbsIfTable,
       "ccdPrbsIfEntry": ccdPrbsIfEntry,
       "ccdPrbsIfAction": ccdPrbsIfAction,
       "ccdPrbsIfActionStatus": ccdPrbsIfActionStatus,
       "ccdPrbsIfTestErrors": ccdPrbsIfTestErrors,
       "ccdPrbsIfTestErrorsResetTime": ccdPrbsIfTestErrorsResetTime,
       "ccdPrbsIfTestErrorsMaxValue": ccdPrbsIfTestErrorsMaxValue,
       "ccdTdrObjects": ccdTdrObjects,
       "ccdTdrIfTable": ccdTdrIfTable,
       "ccdTdrIfEntry": ccdTdrIfEntry,
       "ccdTdrIfAction": ccdTdrIfAction,
       "ccdTdrIfActionStatus": ccdTdrIfActionStatus,
       "ccdTdrIfLastTestTime": ccdTdrIfLastTestTime,
       "ccdTdrIfResultValid": ccdTdrIfResultValid,
       "ccdTdrIfResultTable": ccdTdrIfResultTable,
       "ccdTdrIfResultEntry": ccdTdrIfResultEntry,
       "ccdTdrIfResultPairIndex": ccdTdrIfResultPairIndex,
       "ccdTdrIfResultPairChannel": ccdTdrIfResultPairChannel,
       "ccdTdrIfResultPairLength": ccdTdrIfResultPairLength,
       "ccdTdrIfResultPairLenAccuracy": ccdTdrIfResultPairLenAccuracy,
       "ccdTdrIfResultPairDistToFault": ccdTdrIfResultPairDistToFault,
       "ccdTdrIfResultPairDistAccuracy": ccdTdrIfResultPairDistAccuracy,
       "ccdTdrIfResultPairLengthUnit": ccdTdrIfResultPairLengthUnit,
       "ccdTdrIfResultPairStatus": ccdTdrIfResultPairStatus,
       "ciscoCableDiagMIBConform": ciscoCableDiagMIBConform,
       "ciscoCableDiagMIBCompliances": ciscoCableDiagMIBCompliances,
       "ciscoCableDiagMIBComplianceRev1": ciscoCableDiagMIBComplianceRev1,
       "ciscoCableDiagMIBGroups": ciscoCableDiagMIBGroups,
       "ccdPrbsGroup": ccdPrbsGroup,
       "ccdTdrGroup": ccdTdrGroup}
)
