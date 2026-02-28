# SNMP MIB module (CISCO-OAM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OAM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:10 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(OwnerString,) = mibBuilder.importSymbols(
    "RMON-MIB",
    "OwnerString")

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

ciscoOamPingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 15)
)
if mibBuilder.loadTexts:
    ciscoOamPingMIB.setRevisions(
        ("2006-02-17 00:00",
         "2003-06-27 00:00",
         "2003-04-04 00:00",
         "1996-05-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoOamPingMIB.setLastUpdated("200602170000Z")
if mibBuilder.loadTexts:
    ciscoOamPingMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoOamPingMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoOamPingMIB.setDescription("A MIB module for invoking OAM loopback Ping on ATM connections.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoOAMPingDir(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("forward", 1),
          ("backward", 2))
    )

    if mibBuilder.loadTexts:
        description = "Direction in which the OAM segment cells are sent: forward : send OAM loopback cells in the direction form the originator towards the destination of the connection. backward : send OAM loopback cells in the direction towards the originator of the connection."


class CiscoOAMPingStatus(TextualConvention, Integer32):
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
        *(("success", 1),
          ("timeOut", 2),
          ("resourceNotAvailable", 3),
          ("aborted", 4),
          ("inProgress", 5),
          ("noResponseData", 6),
          ("failToStart", 7))
    )

    if mibBuilder.loadTexts:
        description = "Defines possible test status. success(1) - The test has completed. timeOut(2) - The test has been failed because the test does not receive loopback cell response from remote endpoint and it times out. resourceNotAvailable(3) - The resources required by the test is not available, such as other application is testing on the same endpoint. aborted(4) - The test is aborted due to the removal of connection endpoint or failed to proceed. inProgress(5) - The endpoint is still in progress of testing and waiting for the response. noResponseData(6) - If the test receives response from the remote end but without any data. failToStart(7) - The test fails to kickoff (internal messaging timeout)."


# MIB Managed Objects in the order of their OIDs

_CiscoOamPingMIBObjects_ObjectIdentity = ObjectIdentity
ciscoOamPingMIBObjects = _CiscoOamPingMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1)
)
_OamLoopbackPingTable_Object = MibTable
oamLoopbackPingTable = _OamLoopbackPingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1)
)
if mibBuilder.loadTexts:
    oamLoopbackPingTable.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingTable.setDescription("A table of OAM loopback request entries. (This table is similar to the CISCO-PING-MIB.)")
_OamLoopbackPingEntry_Object = MibTableRow
oamLoopbackPingEntry = _OamLoopbackPingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1)
)
oamLoopbackPingEntry.setIndexNames(
    (0, "CISCO-OAM-MIB", "oamLoopbackPingSerialNumber"),
)
if mibBuilder.loadTexts:
    oamLoopbackPingEntry.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingEntry.setDescription("A OAM loopback request entry. A management station wishing to create an entry should first generate a pseudo-random serial number to be used as the index to this sparse table. The NMS should then create the associated instance of the row status and row owner objects. It must also, either in the same or in successive PDUs, create the associated instances specifying the VPI and VCI values. It should also modify the default values for the other configuration objects if the defaults are not appropriate. Once the appropriate instance of all the configuration objects have been created, either by an explicit SNMP set request or by default, the row status should be set to active to initiate the request. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo as well as specifies valid values for the non-defaulted configuration objects. Once the OAM sequence has been activated, it cannot be stopped -- it will run until the configured number of cells have been sent. Once the sequence completes, the management station should retrieve the values of the status objects of interest, and should then delete the entry. In order to prevent old entries from clogging the table, entries will be aged out, but an entry will never be deleted within 5 minutes of completing.")


class _OamLoopbackPingSerialNumber_Type(Integer32):
    """Custom type oamLoopbackPingSerialNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_OamLoopbackPingSerialNumber_Type.__name__ = "Integer32"
_OamLoopbackPingSerialNumber_Object = MibTableColumn
oamLoopbackPingSerialNumber = _OamLoopbackPingSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 1),
    _OamLoopbackPingSerialNumber_Type()
)
oamLoopbackPingSerialNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    oamLoopbackPingSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingSerialNumber.setDescription("Object which identifies a unique entry in the oamLoopbackPingTable. A management station wishing to initiate a OAM-loopback operation should use a pseudo-random value for this object when creating or modifying an instance of an oamLoopbackPingEntry. The RowStatus semantics of the oamLoopbackPingEntryStatus object will prevent access conflicts.")


class _OamLoopbackPingInterface_Type(Integer32):
    """Custom type oamLoopbackPingInterface based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_OamLoopbackPingInterface_Type.__name__ = "Integer32"
_OamLoopbackPingInterface_Object = MibTableColumn
oamLoopbackPingInterface = _OamLoopbackPingInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 2),
    _OamLoopbackPingInterface_Type()
)
oamLoopbackPingInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingInterface.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingInterface.setDescription("The interface of the connection on which OAM loopbacks are to be sent. Once an instance of this object is created, its value can not be changed. The value specified for this object must equate to a value of ifIndex in the ifTable.")


class _OamLoopbackPingVpi_Type(Integer32):
    """Custom type oamLoopbackPingVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_OamLoopbackPingVpi_Type.__name__ = "Integer32"
_OamLoopbackPingVpi_Object = MibTableColumn
oamLoopbackPingVpi = _OamLoopbackPingVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 3),
    _OamLoopbackPingVpi_Type()
)
oamLoopbackPingVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingVpi.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingVpi.setDescription("The VPI of the connection on which OAM loopbacks are to be sent. Once an instance of this object is created, its value can not be changed.")


class _OamLoopbackPingVci_Type(Integer32):
    """Custom type oamLoopbackPingVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_OamLoopbackPingVci_Type.__name__ = "Integer32"
_OamLoopbackPingVci_Object = MibTableColumn
oamLoopbackPingVci = _OamLoopbackPingVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 4),
    _OamLoopbackPingVci_Type()
)
oamLoopbackPingVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingVci.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingVci.setDescription("Either -1 or the VCI of the connection on which F5 OAM loopback cells are to be sent. If the value of this object is -1, then an F4 OAM loopback cells will be sent on the VPC indicated by oamLoopbackPingVpi. An instance of this object cannot be created until the associated instance of oamLoopbackPingVpi is created. Once an instance of this object is created, its value can not be changed.")


class _OamLoopbackPingType_Type(Integer32):
    """Custom type oamLoopbackPingType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("segment", 1),
          ("end2end", 2))
    )


_OamLoopbackPingType_Type.__name__ = "Integer32"
_OamLoopbackPingType_Object = MibTableColumn
oamLoopbackPingType = _OamLoopbackPingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 5),
    _OamLoopbackPingType_Type()
)
oamLoopbackPingType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingType.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingType.setDescription("The type of OAM loopback to be performed.")


class _OamLoopbackPingLocation_Type(OctetString):
    """Custom type oamLoopbackPingLocation based on OctetString"""
    defaultHexValue = "FF"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_OamLoopbackPingLocation_Type.__name__ = "OctetString"
_OamLoopbackPingLocation_Object = MibTableColumn
oamLoopbackPingLocation = _OamLoopbackPingLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 6),
    _OamLoopbackPingLocation_Type()
)
oamLoopbackPingLocation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingLocation.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingLocation.setDescription("The value to be placed in the 'Loopback Location ID' field of the OAM loopback cell. If this value is less than 16 octets in length, then it will be appended with zero-valued octets to form the required 96-bit value. One possibility is to set this value to the IP-address of the node at which the OAM loopback is to occur. An instance of this object cannot be created until the associated instance of oamLoopbackPingVpi is created. Once an instance of this object is created, its value can not be changed.")


class _OamLoopbackPingLocationFlag_Type(Integer32):
    """Custom type oamLoopbackPingLocationFlag based on Integer32"""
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
        *(("ipAddress", 1),
          ("nsapPrefix", 2),
          ("fixed16byteValue", 3))
    )


_OamLoopbackPingLocationFlag_Type.__name__ = "Integer32"
_OamLoopbackPingLocationFlag_Object = MibTableColumn
oamLoopbackPingLocationFlag = _OamLoopbackPingLocationFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 7),
    _OamLoopbackPingLocationFlag_Type()
)
oamLoopbackPingLocationFlag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingLocationFlag.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingLocationFlag.setDescription("Specifies what kind of information is embedded into the oamLoopbackPingLocation string. This flag is ignored when oamLoopbackPingType is set to segment.")


class _OamLoopbackPingCount_Type(Integer32):
    """Custom type oamLoopbackPingCount based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_OamLoopbackPingCount_Type.__name__ = "Integer32"
_OamLoopbackPingCount_Object = MibTableColumn
oamLoopbackPingCount = _OamLoopbackPingCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 8),
    _OamLoopbackPingCount_Type()
)
oamLoopbackPingCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingCount.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingCount.setDescription("Specifies the number of OAM loopback cells to send to the target in this sequence.")


class _OamLoopbackPingTimeout_Type(Integer32):
    """Custom type oamLoopbackPingTimeout based on Integer32"""
    defaultValue = 1000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600000),
    )


_OamLoopbackPingTimeout_Type.__name__ = "Integer32"
_OamLoopbackPingTimeout_Object = MibTableColumn
oamLoopbackPingTimeout = _OamLoopbackPingTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 9),
    _OamLoopbackPingTimeout_Type()
)
oamLoopbackPingTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingTimeout.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    oamLoopbackPingTimeout.setDescription("Specifies the amount of time to wait for a response to a transmitted OAM loopback cells before declaring the OAM loopback cells as 'dropped.'")


class _OamLoopbackPingDelay_Type(Integer32):
    """Custom type oamLoopbackPingDelay based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600000),
    )


_OamLoopbackPingDelay_Type.__name__ = "Integer32"
_OamLoopbackPingDelay_Object = MibTableColumn
oamLoopbackPingDelay = _OamLoopbackPingDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 10),
    _OamLoopbackPingDelay_Type()
)
oamLoopbackPingDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingDelay.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    oamLoopbackPingDelay.setDescription("Specifies the minimum amount of time to wait before sending the next OAM loopback cell in a sequence after receiving a response or declaring a timeout for a previous OAM cell. The actual delay may be greater due to internal task scheduling.")


class _OamLoopbackPingTrapOnCompletion_Type(TruthValue):
    """Custom type oamLoopbackPingTrapOnCompletion based on TruthValue"""
    defaultValue = 2


_OamLoopbackPingTrapOnCompletion_Type.__name__ = "TruthValue"
_OamLoopbackPingTrapOnCompletion_Object = MibTableColumn
oamLoopbackPingTrapOnCompletion = _OamLoopbackPingTrapOnCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 11),
    _OamLoopbackPingTrapOnCompletion_Type()
)
oamLoopbackPingTrapOnCompletion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingTrapOnCompletion.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingTrapOnCompletion.setDescription("Specifies whether or not a oamLoopbackPingCompletion trap should be issued on completion of the sequence of OAM loopback cells. If such a trap is desired, it is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the trap to be delivered.")
_OamLoopbackPingSentCells_Type = Counter32
_OamLoopbackPingSentCells_Object = MibTableColumn
oamLoopbackPingSentCells = _OamLoopbackPingSentCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 12),
    _OamLoopbackPingSentCells_Type()
)
oamLoopbackPingSentCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingSentCells.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingSentCells.setDescription("The number of OAM loopback cells that have been sent to the target in this sequence.")
_OamLoopbackPingReceivedCells_Type = Counter32
_OamLoopbackPingReceivedCells_Object = MibTableColumn
oamLoopbackPingReceivedCells = _OamLoopbackPingReceivedCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 13),
    _OamLoopbackPingReceivedCells_Type()
)
oamLoopbackPingReceivedCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingReceivedCells.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingReceivedCells.setDescription("The number of OAM loopback cells that have been received from the target in this sequence.")


class _OamLoopbackPingMinRtt_Type(Integer32):
    """Custom type oamLoopbackPingMinRtt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_OamLoopbackPingMinRtt_Type.__name__ = "Integer32"
_OamLoopbackPingMinRtt_Object = MibTableColumn
oamLoopbackPingMinRtt = _OamLoopbackPingMinRtt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 14),
    _OamLoopbackPingMinRtt_Type()
)
oamLoopbackPingMinRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingMinRtt.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingMinRtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    oamLoopbackPingMinRtt.setDescription("The minimum round trip time of all the OAM loopback cells that have been sent in this sequence. This object will not be created until the first OAM loopback response in a sequence is received.")


class _OamLoopbackPingAvgRtt_Type(Integer32):
    """Custom type oamLoopbackPingAvgRtt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_OamLoopbackPingAvgRtt_Type.__name__ = "Integer32"
_OamLoopbackPingAvgRtt_Object = MibTableColumn
oamLoopbackPingAvgRtt = _OamLoopbackPingAvgRtt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 15),
    _OamLoopbackPingAvgRtt_Type()
)
oamLoopbackPingAvgRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingAvgRtt.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingAvgRtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    oamLoopbackPingAvgRtt.setDescription("The average round trip time of all the OAM loopback cells that have been sent in this sequence. This object will not be created until the first OAM loopback response in a sequence is received.")


class _OamLoopbackPingMaxRtt_Type(Integer32):
    """Custom type oamLoopbackPingMaxRtt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_OamLoopbackPingMaxRtt_Type.__name__ = "Integer32"
_OamLoopbackPingMaxRtt_Object = MibTableColumn
oamLoopbackPingMaxRtt = _OamLoopbackPingMaxRtt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 16),
    _OamLoopbackPingMaxRtt_Type()
)
oamLoopbackPingMaxRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingMaxRtt.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingMaxRtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    oamLoopbackPingMaxRtt.setDescription("The maximum round trip time of all the OAM loopback cells that have been sent in this sequence. This object will not be created until the first OAM loopback response in a sequence is received.")
_OamLoopbackPingCompleted_Type = TruthValue
_OamLoopbackPingCompleted_Object = MibTableColumn
oamLoopbackPingCompleted = _OamLoopbackPingCompleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 17),
    _OamLoopbackPingCompleted_Type()
)
oamLoopbackPingCompleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingCompleted.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingCompleted.setDescription("Set to true when all the OAM loopback cells in this sequence have been either responded to or timed out.")
_OamLoopbackPingEntryOwner_Type = OwnerString
_OamLoopbackPingEntryOwner_Object = MibTableColumn
oamLoopbackPingEntryOwner = _OamLoopbackPingEntryOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 18),
    _OamLoopbackPingEntryOwner_Type()
)
oamLoopbackPingEntryOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingEntryOwner.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingEntryOwner.setDescription("The entity that configured this entry.")
_OamLoopbackPingEntryStatus_Type = RowStatus
_OamLoopbackPingEntryStatus_Object = MibTableColumn
oamLoopbackPingEntryStatus = _OamLoopbackPingEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 19),
    _OamLoopbackPingEntryStatus_Type()
)
oamLoopbackPingEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingEntryStatus.setDescription("The status of this table entry. Once the entry status is set to active, the associate entry cannot be modified until the sequence completes (oamLoopbackPingCompleted is true).")
_OamLoopbackPingDir_Type = CiscoOAMPingDir
_OamLoopbackPingDir_Object = MibTableColumn
oamLoopbackPingDir = _OamLoopbackPingDir_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 20),
    _OamLoopbackPingDir_Type()
)
oamLoopbackPingDir.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopbackPingDir.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingDir.setDescription("This object set the traveling direction of the OAM segment loopback cells which are injected to the connection endpoint.")
_OamLoopbackPingOperStatus_Type = CiscoOAMPingStatus
_OamLoopbackPingOperStatus_Object = MibTableColumn
oamLoopbackPingOperStatus = _OamLoopbackPingOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 21),
    _OamLoopbackPingOperStatus_Type()
)
oamLoopbackPingOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingOperStatus.setDescription("This object indicates the ping test status.")
_OamLoopbackPingExecTime_Type = TimeStamp
_OamLoopbackPingExecTime_Object = MibTableColumn
oamLoopbackPingExecTime = _OamLoopbackPingExecTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 22),
    _OamLoopbackPingExecTime_Type()
)
oamLoopbackPingExecTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingExecTime.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingExecTime.setDescription("The value of sysUpTime when the MIB object is created which triggers the loppback ping test.")


class _OamLoopbackPingMinRttuSec_Type(Integer32):
    """Custom type oamLoopbackPingMinRttuSec based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_OamLoopbackPingMinRttuSec_Type.__name__ = "Integer32"
_OamLoopbackPingMinRttuSec_Object = MibTableColumn
oamLoopbackPingMinRttuSec = _OamLoopbackPingMinRttuSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 23),
    _OamLoopbackPingMinRttuSec_Type()
)
oamLoopbackPingMinRttuSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingMinRttuSec.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingMinRttuSec.setUnits("microseconds")
if mibBuilder.loadTexts:
    oamLoopbackPingMinRttuSec.setDescription("The minimum round trip time of all the OAM loopback cells that have been sent in this sequence. This object will not be created until the first OAM loopback response in a sequence is received. Notes: this object is the same as oamLoopbackPingMinRtt but the unit is in microseconds instead of milliseconds.")


class _OamLoopbackPingAvgRttuSec_Type(Integer32):
    """Custom type oamLoopbackPingAvgRttuSec based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_OamLoopbackPingAvgRttuSec_Type.__name__ = "Integer32"
_OamLoopbackPingAvgRttuSec_Object = MibTableColumn
oamLoopbackPingAvgRttuSec = _OamLoopbackPingAvgRttuSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 24),
    _OamLoopbackPingAvgRttuSec_Type()
)
oamLoopbackPingAvgRttuSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingAvgRttuSec.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingAvgRttuSec.setUnits("microseconds")
if mibBuilder.loadTexts:
    oamLoopbackPingAvgRttuSec.setDescription("The average round trip time of all the OAM loopback cells that have been sent in this sequence. This object will not be created until the first OAM loopback response in a sequence is received. Notes: this object is the same as oamLoopbackPingAvgRtt but the unit is in microseconds instead of milliseconds.")


class _OamLoopbackPingMaxRttuSec_Type(Integer32):
    """Custom type oamLoopbackPingMaxRttuSec based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_OamLoopbackPingMaxRttuSec_Type.__name__ = "Integer32"
_OamLoopbackPingMaxRttuSec_Object = MibTableColumn
oamLoopbackPingMaxRttuSec = _OamLoopbackPingMaxRttuSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 1, 1, 25),
    _OamLoopbackPingMaxRttuSec_Type()
)
oamLoopbackPingMaxRttuSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    oamLoopbackPingMaxRttuSec.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackPingMaxRttuSec.setUnits("microseconds")
if mibBuilder.loadTexts:
    oamLoopbackPingMaxRttuSec.setDescription("The maximum round trip time of all the OAM loopback cells that have been sent in this sequence. This object will not be created until the first OAM loopback response in a sequence is received. Notes: this object is the same as oamLoopbackPingMaxRtt but the unit is in microseconds instead of milliseconds.")
_OamLoopbackSegEndPointTable_Object = MibTable
oamLoopbackSegEndPointTable = _OamLoopbackSegEndPointTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 2)
)
if mibBuilder.loadTexts:
    oamLoopbackSegEndPointTable.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackSegEndPointTable.setDescription("This table contains a list of OAM loopback segment endpoints. When the endpoint is an OAM segment endpoint, it is able to send ATM segment loop back cells or loop back the cells to the originator which initiates the OAM loop back ping test. The provisioning of this table is required if the loopback ping test type (oamLoopbackPingType) in oamLoopbackPingTable is 'segment', and the endpoint under test or the remote ping endpoint is not OAM segment loopback endpoints.")
_OamLoopbackSegEndPointEntry_Object = MibTableRow
oamLoopbackSegEndPointEntry = _OamLoopbackSegEndPointEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 2, 1)
)
oamLoopbackSegEndPointEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OAM-MIB", "oamLoopSegVpi"),
    (0, "CISCO-OAM-MIB", "oamLoopSegVci"),
)
if mibBuilder.loadTexts:
    oamLoopbackSegEndPointEntry.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopbackSegEndPointEntry.setDescription("An entry in the segment endpoint table.")


class _OamLoopSegVpi_Type(Unsigned32):
    """Custom type oamLoopSegVpi based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_OamLoopSegVpi_Type.__name__ = "Unsigned32"
_OamLoopSegVpi_Object = MibTableColumn
oamLoopSegVpi = _OamLoopSegVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 2, 1, 1),
    _OamLoopSegVpi_Type()
)
oamLoopSegVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    oamLoopSegVpi.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopSegVpi.setDescription("The VPI value of a VP or VC connection.")


class _OamLoopSegVci_Type(Unsigned32):
    """Custom type oamLoopSegVci based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_OamLoopSegVci_Type.__name__ = "Unsigned32"
_OamLoopSegVci_Object = MibTableColumn
oamLoopSegVci = _OamLoopSegVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 2, 1, 2),
    _OamLoopSegVci_Type()
)
oamLoopSegVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    oamLoopSegVci.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopSegVci.setDescription("The VCI value of VC connection. For a VPC connection, the VCI value is 0.")
_OamLoopSegRowStatus_Type = RowStatus
_OamLoopSegRowStatus_Object = MibTableColumn
oamLoopSegRowStatus = _OamLoopSegRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 1, 2, 1, 3),
    _OamLoopSegRowStatus_Type()
)
oamLoopSegRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    oamLoopSegRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    oamLoopSegRowStatus.setDescription("To create, delete an OAM segment entry. Only the value 'active', 'createAndGo', and 'destroy' are supported. If the connection endpoint does not exist, the entry could not be created. If the associated ATM connection is de-routed or deleted, the connection endpoint is gone. The associated row entry will be removed automatically.")
_OamLoopbackPingMIBTrapPrefix_ObjectIdentity = ObjectIdentity
oamLoopbackPingMIBTrapPrefix = _OamLoopbackPingMIBTrapPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 2)
)
_OamLoopbackPingMIBTraps_ObjectIdentity = ObjectIdentity
oamLoopbackPingMIBTraps = _OamLoopbackPingMIBTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 2, 0)
)
_CiscoOamPingMIBConformance_ObjectIdentity = ObjectIdentity
ciscoOamPingMIBConformance = _CiscoOamPingMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3)
)
_CiscoOamPingMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoOamPingMIBCompliances = _CiscoOamPingMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 1)
)
_CiscoOamPingMIBGroups_ObjectIdentity = ObjectIdentity
ciscoOamPingMIBGroups = _CiscoOamPingMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 2)
)

# Managed Objects groups

ciscoOamPingMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 2, 1)
)
ciscoOamPingMIBGroup.setObjects(
      *(("CISCO-OAM-MIB", "oamLoopbackPingInterface"),
        ("CISCO-OAM-MIB", "oamLoopbackPingVpi"),
        ("CISCO-OAM-MIB", "oamLoopbackPingVci"),
        ("CISCO-OAM-MIB", "oamLoopbackPingCount"),
        ("CISCO-OAM-MIB", "oamLoopbackPingType"),
        ("CISCO-OAM-MIB", "oamLoopbackPingLocation"),
        ("CISCO-OAM-MIB", "oamLoopbackPingLocationFlag"),
        ("CISCO-OAM-MIB", "oamLoopbackPingTimeout"),
        ("CISCO-OAM-MIB", "oamLoopbackPingDelay"),
        ("CISCO-OAM-MIB", "oamLoopbackPingTrapOnCompletion"),
        ("CISCO-OAM-MIB", "oamLoopbackPingSentCells"),
        ("CISCO-OAM-MIB", "oamLoopbackPingReceivedCells"),
        ("CISCO-OAM-MIB", "oamLoopbackPingMinRtt"),
        ("CISCO-OAM-MIB", "oamLoopbackPingAvgRtt"),
        ("CISCO-OAM-MIB", "oamLoopbackPingMaxRtt"),
        ("CISCO-OAM-MIB", "oamLoopbackPingCompleted"),
        ("CISCO-OAM-MIB", "oamLoopbackPingEntryOwner"),
        ("CISCO-OAM-MIB", "oamLoopbackPingEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoOamPingMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoOamPingMIBGroup.setDescription("A collection of objects providing the ability to invoke the sending of OAM loopback cells.")

ciscoOamPing2MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 2, 2)
)
ciscoOamPing2MIBGroup.setObjects(
      *(("CISCO-OAM-MIB", "oamLoopbackPingInterface"),
        ("CISCO-OAM-MIB", "oamLoopbackPingVpi"),
        ("CISCO-OAM-MIB", "oamLoopbackPingVci"),
        ("CISCO-OAM-MIB", "oamLoopbackPingCount"),
        ("CISCO-OAM-MIB", "oamLoopbackPingType"),
        ("CISCO-OAM-MIB", "oamLoopbackPingLocation"),
        ("CISCO-OAM-MIB", "oamLoopbackPingLocationFlag"),
        ("CISCO-OAM-MIB", "oamLoopbackPingTimeout"),
        ("CISCO-OAM-MIB", "oamLoopbackPingDelay"),
        ("CISCO-OAM-MIB", "oamLoopbackPingTrapOnCompletion"),
        ("CISCO-OAM-MIB", "oamLoopbackPingSentCells"),
        ("CISCO-OAM-MIB", "oamLoopbackPingReceivedCells"),
        ("CISCO-OAM-MIB", "oamLoopbackPingMinRtt"),
        ("CISCO-OAM-MIB", "oamLoopbackPingAvgRtt"),
        ("CISCO-OAM-MIB", "oamLoopbackPingMaxRtt"),
        ("CISCO-OAM-MIB", "oamLoopbackPingCompleted"),
        ("CISCO-OAM-MIB", "oamLoopbackPingEntryOwner"),
        ("CISCO-OAM-MIB", "oamLoopbackPingEntryStatus"),
        ("CISCO-OAM-MIB", "oamLoopbackPingDir"),
        ("CISCO-OAM-MIB", "oamLoopbackPingOperStatus"),
        ("CISCO-OAM-MIB", "oamLoopbackPingExecTime"))
)
if mibBuilder.loadTexts:
    ciscoOamPing2MIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoOamPing2MIBGroup.setDescription("A collection of objects providing the ability to invoke the sending of OAM loopback cells.")

ciscoOamPingSegEndPointGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 2, 3)
)
ciscoOamPingSegEndPointGroup.setObjects(
    ("CISCO-OAM-MIB", "oamLoopSegRowStatus")
)
if mibBuilder.loadTexts:
    ciscoOamPingSegEndPointGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoOamPingSegEndPointGroup.setDescription("A collection of objects providing the ability to provision ATM connection endpoints to be OAM segment loopback endpoint.")

ciscoOamPingMIBGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 2, 5)
)
ciscoOamPingMIBGroupRev3.setObjects(
      *(("CISCO-OAM-MIB", "oamLoopbackPingInterface"),
        ("CISCO-OAM-MIB", "oamLoopbackPingVpi"),
        ("CISCO-OAM-MIB", "oamLoopbackPingVci"),
        ("CISCO-OAM-MIB", "oamLoopbackPingCount"),
        ("CISCO-OAM-MIB", "oamLoopbackPingType"),
        ("CISCO-OAM-MIB", "oamLoopbackPingLocation"),
        ("CISCO-OAM-MIB", "oamLoopbackPingLocationFlag"),
        ("CISCO-OAM-MIB", "oamLoopbackPingTimeout"),
        ("CISCO-OAM-MIB", "oamLoopbackPingDelay"),
        ("CISCO-OAM-MIB", "oamLoopbackPingTrapOnCompletion"),
        ("CISCO-OAM-MIB", "oamLoopbackPingSentCells"),
        ("CISCO-OAM-MIB", "oamLoopbackPingReceivedCells"),
        ("CISCO-OAM-MIB", "oamLoopbackPingMinRtt"),
        ("CISCO-OAM-MIB", "oamLoopbackPingAvgRtt"),
        ("CISCO-OAM-MIB", "oamLoopbackPingMaxRtt"),
        ("CISCO-OAM-MIB", "oamLoopbackPingCompleted"),
        ("CISCO-OAM-MIB", "oamLoopbackPingEntryOwner"),
        ("CISCO-OAM-MIB", "oamLoopbackPingEntryStatus"),
        ("CISCO-OAM-MIB", "oamLoopbackPingDir"),
        ("CISCO-OAM-MIB", "oamLoopbackPingOperStatus"),
        ("CISCO-OAM-MIB", "oamLoopbackPingExecTime"),
        ("CISCO-OAM-MIB", "oamLoopbackPingAvgRttuSec"),
        ("CISCO-OAM-MIB", "oamLoopbackPingMinRttuSec"),
        ("CISCO-OAM-MIB", "oamLoopbackPingMaxRttuSec"))
)
if mibBuilder.loadTexts:
    ciscoOamPingMIBGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoOamPingMIBGroupRev3.setDescription("A collection of objects providing the ability to invoke the sending of OAM loopback cells.")


# Notification objects

oamLoopbackPingCompletionTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 2, 0, 1)
)
oamLoopbackPingCompletionTrap.setObjects(
    ("CISCO-OAM-MIB", "oamLoopbackPingCompleted")
)
if mibBuilder.loadTexts:
    oamLoopbackPingCompletionTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    oamLoopbackPingCompletionTrap.setDescription("A oamLoopbackPingCompleted trap is sent at the completion of a sequence of OAM loopback cells if such a trap was requested when the sequence was initiated.")


# Notifications groups

oamLoopbackNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 2, 4)
)
oamLoopbackNotificationsGroup.setObjects(
    ("CISCO-OAM-MIB", "oamLoopbackPingCompletionTrap")
)
if mibBuilder.loadTexts:
    oamLoopbackNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    oamLoopbackNotificationsGroup.setDescription("A collection of notifications for OAM loopback ping test.")


# Agent capabilities


# Module compliance

ciscoOamPingMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 1, 1)
)
ciscoOamPingMIBCompliance.setObjects(
    ("CISCO-OAM-MIB", "ciscoOamPingMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoOamPingMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoOamPingMIBCompliance.setDescription("The compliance statement for the Cisco OAM MIB.")

ciscoOamPingMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 1, 2)
)
ciscoOamPingMIBCompliance2.setObjects(
      *(("CISCO-OAM-MIB", "ciscoOamPing2MIBGroup"),
        ("CISCO-OAM-MIB", "oamLoopbackNotificationsGroup"),
        ("CISCO-OAM-MIB", "ciscoOamPingSegEndPointGroup"))
)
if mibBuilder.loadTexts:
    ciscoOamPingMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoOamPingMIBCompliance2.setDescription("The compliance statement for the Cisco OAM MIB.")

ciscoOamPingMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 15, 3, 1, 3)
)
ciscoOamPingMIBCompliance3.setObjects(
      *(("CISCO-OAM-MIB", "ciscoOamPingMIBGroupRev3"),
        ("CISCO-OAM-MIB", "oamLoopbackNotificationsGroup"),
        ("CISCO-OAM-MIB", "ciscoOamPingSegEndPointGroup"))
)
if mibBuilder.loadTexts:
    ciscoOamPingMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoOamPingMIBCompliance3.setDescription("The compliance statement for the Cisco OAM MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OAM-MIB",
    **{"CiscoOAMPingDir": CiscoOAMPingDir,
       "CiscoOAMPingStatus": CiscoOAMPingStatus,
       "ciscoOamPingMIB": ciscoOamPingMIB,
       "ciscoOamPingMIBObjects": ciscoOamPingMIBObjects,
       "oamLoopbackPingTable": oamLoopbackPingTable,
       "oamLoopbackPingEntry": oamLoopbackPingEntry,
       "oamLoopbackPingSerialNumber": oamLoopbackPingSerialNumber,
       "oamLoopbackPingInterface": oamLoopbackPingInterface,
       "oamLoopbackPingVpi": oamLoopbackPingVpi,
       "oamLoopbackPingVci": oamLoopbackPingVci,
       "oamLoopbackPingType": oamLoopbackPingType,
       "oamLoopbackPingLocation": oamLoopbackPingLocation,
       "oamLoopbackPingLocationFlag": oamLoopbackPingLocationFlag,
       "oamLoopbackPingCount": oamLoopbackPingCount,
       "oamLoopbackPingTimeout": oamLoopbackPingTimeout,
       "oamLoopbackPingDelay": oamLoopbackPingDelay,
       "oamLoopbackPingTrapOnCompletion": oamLoopbackPingTrapOnCompletion,
       "oamLoopbackPingSentCells": oamLoopbackPingSentCells,
       "oamLoopbackPingReceivedCells": oamLoopbackPingReceivedCells,
       "oamLoopbackPingMinRtt": oamLoopbackPingMinRtt,
       "oamLoopbackPingAvgRtt": oamLoopbackPingAvgRtt,
       "oamLoopbackPingMaxRtt": oamLoopbackPingMaxRtt,
       "oamLoopbackPingCompleted": oamLoopbackPingCompleted,
       "oamLoopbackPingEntryOwner": oamLoopbackPingEntryOwner,
       "oamLoopbackPingEntryStatus": oamLoopbackPingEntryStatus,
       "oamLoopbackPingDir": oamLoopbackPingDir,
       "oamLoopbackPingOperStatus": oamLoopbackPingOperStatus,
       "oamLoopbackPingExecTime": oamLoopbackPingExecTime,
       "oamLoopbackPingMinRttuSec": oamLoopbackPingMinRttuSec,
       "oamLoopbackPingAvgRttuSec": oamLoopbackPingAvgRttuSec,
       "oamLoopbackPingMaxRttuSec": oamLoopbackPingMaxRttuSec,
       "oamLoopbackSegEndPointTable": oamLoopbackSegEndPointTable,
       "oamLoopbackSegEndPointEntry": oamLoopbackSegEndPointEntry,
       "oamLoopSegVpi": oamLoopSegVpi,
       "oamLoopSegVci": oamLoopSegVci,
       "oamLoopSegRowStatus": oamLoopSegRowStatus,
       "oamLoopbackPingMIBTrapPrefix": oamLoopbackPingMIBTrapPrefix,
       "oamLoopbackPingMIBTraps": oamLoopbackPingMIBTraps,
       "oamLoopbackPingCompletionTrap": oamLoopbackPingCompletionTrap,
       "ciscoOamPingMIBConformance": ciscoOamPingMIBConformance,
       "ciscoOamPingMIBCompliances": ciscoOamPingMIBCompliances,
       "ciscoOamPingMIBCompliance": ciscoOamPingMIBCompliance,
       "ciscoOamPingMIBCompliance2": ciscoOamPingMIBCompliance2,
       "ciscoOamPingMIBCompliance3": ciscoOamPingMIBCompliance3,
       "ciscoOamPingMIBGroups": ciscoOamPingMIBGroups,
       "ciscoOamPingMIBGroup": ciscoOamPingMIBGroup,
       "ciscoOamPing2MIBGroup": ciscoOamPing2MIBGroup,
       "ciscoOamPingSegEndPointGroup": ciscoOamPingSegEndPointGroup,
       "oamLoopbackNotificationsGroup": oamLoopbackNotificationsGroup,
       "ciscoOamPingMIBGroupRev3": ciscoOamPingMIBGroupRev3}
)
