# SNMP MIB module (DISMAN-PING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DISMAN-PING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:24:30 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

pingMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 80)
)
if mibBuilder.loadTexts:
    pingMIB.setRevisions(
        ("2000-09-21 00:00",)
    )
if mibBuilder.loadTexts:
    pingMIB.setLastUpdated("200009210000Z")
if mibBuilder.loadTexts:
    pingMIB.setOrganization("IETF Distributed Management Working Group")
if mibBuilder.loadTexts:
    pingMIB.setContactInfo("Kenneth White International Business Machines Corporation Network Computing Software Division Research Triangle Park, NC, USA E-mail: wkenneth@us.ibm.com")
if mibBuilder.loadTexts:
    pingMIB.setDescription("The Ping MIB (DISMAN-PING-MIB) provides the capability of controlling the use of the ping function at a remote host.")


# Types definitions


# TEXTUAL-CONVENTIONS



class OperationResponseStatus(TextualConvention, Integer32):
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
              11)
        )
    )
    namedValues = NamedValues(
        *(("responseReceived", 1),
          ("unknown", 2),
          ("internalError", 3),
          ("requestTimedOut", 4),
          ("unknownDestinationAddress", 5),
          ("noRouteToTarget", 6),
          ("interfaceInactiveToTarget", 7),
          ("arpFailure", 8),
          ("maxConcurrentLimitReached", 9),
          ("unableToResolveDnsName", 10),
          ("invalidHostAddress", 11))
    )

    if mibBuilder.loadTexts:
        description = "Used to report the result of an operation: responseReceived(1) - Operation completes successfully. unknown(2) - Operation failed due to unknown error. internalError(3) - An implementation detected an error in its own processing that caused an operation to fail. requestTimedOut(4) - Operation failed to receive a valid reply within the time limit imposed on it. unknownDestinationAddress(5) - Invalid destination address. noRouteToTarget(6) - Could not find a route to target. interfaceInactiveToTarget(7) - The interface to be used in sending a probe is inactive without an alternate route existing. arpFailure(8) - Unable to resolve a target address to a media specific address. maxConcurrentLimitReached(9) - The maximum number of concurrent active operations would have been exceeded if the corresponding operation was allowed. unableToResolveDnsName(10) - The DNS name specified was unable to be mapped to an IP address. invalidHostAddress(11) - The IP address for a host has been determined to be invalid. Examples of this are broadcast or multicast addresses."


# MIB Managed Objects in the order of their OIDs

_PingNotifications_ObjectIdentity = ObjectIdentity
pingNotifications = _PingNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 0)
)
_PingObjects_ObjectIdentity = ObjectIdentity
pingObjects = _PingObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 1)
)


class _PingMaxConcurrentRequests_Type(Unsigned32):
    """Custom type pingMaxConcurrentRequests based on Unsigned32"""
    defaultValue = 10


_PingMaxConcurrentRequests_Type.__name__ = "Unsigned32"
_PingMaxConcurrentRequests_Object = MibScalar
pingMaxConcurrentRequests = _PingMaxConcurrentRequests_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 1),
    _PingMaxConcurrentRequests_Type()
)
pingMaxConcurrentRequests.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pingMaxConcurrentRequests.setStatus("current")
if mibBuilder.loadTexts:
    pingMaxConcurrentRequests.setUnits("requests")
if mibBuilder.loadTexts:
    pingMaxConcurrentRequests.setDescription("The maximum number of concurrent active ping requests that are allowed within an agent implementation. A value of 0 for this object implies that there is no limit for the number of concurrent active requests in effect.")
_PingCtlTable_Object = MibTable
pingCtlTable = _PingCtlTable_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2)
)
if mibBuilder.loadTexts:
    pingCtlTable.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlTable.setDescription("Defines the ping Control Table for providing, via SNMP, the capability of performing ping operations at a remote host. The results of these operations are stored in the pingResultsTable and the pingProbeHistoryTable.")
_PingCtlEntry_Object = MibTableRow
pingCtlEntry = _PingCtlEntry_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1)
)
pingCtlEntry.setIndexNames(
    (0, "DISMAN-PING-MIB", "pingCtlOwnerIndex"),
    (0, "DISMAN-PING-MIB", "pingCtlTestName"),
)
if mibBuilder.loadTexts:
    pingCtlEntry.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlEntry.setDescription("Defines an entry in the pingCtlTable. The first index element, pingCtlOwnerIndex, is of type SnmpAdminString, a textual convention that allows for use of the SNMPv3 View-Based Access Control Model (RFC 2575 [11], VACM) and allows an management application to identify its entries. The second index, pingCtlTestName (also an SnmpAdminString), enables the same management application to have multiple outstanding requests.")


class _PingCtlOwnerIndex_Type(SnmpAdminString):
    """Custom type pingCtlOwnerIndex based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_PingCtlOwnerIndex_Type.__name__ = "SnmpAdminString"
_PingCtlOwnerIndex_Object = MibTableColumn
pingCtlOwnerIndex = _PingCtlOwnerIndex_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 1),
    _PingCtlOwnerIndex_Type()
)
pingCtlOwnerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pingCtlOwnerIndex.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlOwnerIndex.setDescription("To facilitate the provisioning of access control by a security administrator using the View-Based Access Control Model (RFC 2575, VACM) for tables in which multiple users may need to independently create or modify entries, the initial index is used as an 'owner index'. Such an initial index has a syntax of SnmpAdminString, and can thus be trivially mapped to a securityName or groupName as defined in VACM, in accordance with a security policy. When used in conjunction with such a security policy all entries in the table belonging to a particular user (or group) will have the same value for this initial index. For a given user's entries in a particular table, the object identifiers for the information in these entries will have the same subidentifiers (except for the 'column' subidentifier) up to the end of the encoded owner index. To configure VACM to permit access to this portion of the table, one would create vacmViewTreeFamilyTable entries with the value of vacmViewTreeFamilySubtree including the owner index portion, and vacmViewTreeFamilyMask 'wildcarding' the column subidentifier. More elaborate configurations are possible.")


class _PingCtlTestName_Type(SnmpAdminString):
    """Custom type pingCtlTestName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_PingCtlTestName_Type.__name__ = "SnmpAdminString"
_PingCtlTestName_Object = MibTableColumn
pingCtlTestName = _PingCtlTestName_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 2),
    _PingCtlTestName_Type()
)
pingCtlTestName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pingCtlTestName.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlTestName.setDescription("The name of the ping test. This is locally unique, within the scope of an pingCtlOwnerIndex.")


class _PingCtlTargetAddressType_Type(InetAddressType):
    """Custom type pingCtlTargetAddressType based on InetAddressType"""
    defaultValue = 0


_PingCtlTargetAddressType_Type.__name__ = "InetAddressType"
_PingCtlTargetAddressType_Object = MibTableColumn
pingCtlTargetAddressType = _PingCtlTargetAddressType_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 3),
    _PingCtlTargetAddressType_Type()
)
pingCtlTargetAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlTargetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlTargetAddressType.setDescription("Specifies the type of host address to be used at a remote host for performing a ping operation.")


class _PingCtlTargetAddress_Type(InetAddress):
    """Custom type pingCtlTargetAddress based on InetAddress"""
    defaultHexValue = ""


_PingCtlTargetAddress_Type.__name__ = "InetAddress"
_PingCtlTargetAddress_Object = MibTableColumn
pingCtlTargetAddress = _PingCtlTargetAddress_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 4),
    _PingCtlTargetAddress_Type()
)
pingCtlTargetAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlTargetAddress.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlTargetAddress.setDescription("Specifies the host address to be used at a remote host for performing a ping operation. The host address type is determined by the object value of corresponding pingCtlTargetAddressType. A value for this object MUST be set prior to transitioning its corresponding pingCtlEntry to active(1) via pingCtlRowStatus.")


class _PingCtlDataSize_Type(Unsigned32):
    """Custom type pingCtlDataSize based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65507),
    )


_PingCtlDataSize_Type.__name__ = "Unsigned32"
_PingCtlDataSize_Object = MibTableColumn
pingCtlDataSize = _PingCtlDataSize_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 5),
    _PingCtlDataSize_Type()
)
pingCtlDataSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlDataSize.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlDataSize.setUnits("octets")
if mibBuilder.loadTexts:
    pingCtlDataSize.setDescription("Specifies the size of the data portion to be transmitted in a ping operation in octets. A ping request is usually an ICMP message encoded into an IP packet. An IP packet has a maximum size of 65535 octets. Subtracting the size of the ICMP or UDP header (both 8 octets) and the size of the IP header (20 octets) yields a maximum size of 65507 octets.")


class _PingCtlTimeOut_Type(Unsigned32):
    """Custom type pingCtlTimeOut based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_PingCtlTimeOut_Type.__name__ = "Unsigned32"
_PingCtlTimeOut_Object = MibTableColumn
pingCtlTimeOut = _PingCtlTimeOut_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 6),
    _PingCtlTimeOut_Type()
)
pingCtlTimeOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    pingCtlTimeOut.setDescription("Specifies the time-out value, in seconds, for a remote ping operation.")


class _PingCtlProbeCount_Type(Unsigned32):
    """Custom type pingCtlProbeCount based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_PingCtlProbeCount_Type.__name__ = "Unsigned32"
_PingCtlProbeCount_Object = MibTableColumn
pingCtlProbeCount = _PingCtlProbeCount_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 7),
    _PingCtlProbeCount_Type()
)
pingCtlProbeCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlProbeCount.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlProbeCount.setUnits("probes")
if mibBuilder.loadTexts:
    pingCtlProbeCount.setDescription("Specifies the number of times to perform a ping operation at a remote host.")


class _PingCtlAdminStatus_Type(Integer32):
    """Custom type pingCtlAdminStatus based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_PingCtlAdminStatus_Type.__name__ = "Integer32"
_PingCtlAdminStatus_Object = MibTableColumn
pingCtlAdminStatus = _PingCtlAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 8),
    _PingCtlAdminStatus_Type()
)
pingCtlAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlAdminStatus.setDescription("Reflects the desired state that a pingCtlEntry should be in: enabled(1) - Attempt to activate the test as defined by this pingCtlEntry. disabled(2) - Deactivate the test as defined by this pingCtlEntry. Refer to the corresponding pingResultsOperStatus to determine the operational state of the test defined by this entry.")


class _PingCtlDataFill_Type(OctetString):
    """Custom type pingCtlDataFill based on OctetString"""
    defaultHexValue = "00"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 1024),
    )


_PingCtlDataFill_Type.__name__ = "OctetString"
_PingCtlDataFill_Object = MibTableColumn
pingCtlDataFill = _PingCtlDataFill_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 9),
    _PingCtlDataFill_Type()
)
pingCtlDataFill.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlDataFill.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlDataFill.setDescription("The content of this object is used together with the corresponding pingCtlDataSize value to determine how to fill the data portion of a probe packet. The option of selecting a data fill pattern can be useful when links are compressed or have data pattern sensitivities. The contents of pingCtlDataFill should be repeated in a ping packet when the size of the data portion of the ping packet is greater than the size of pingCtlDataFill.")


class _PingCtlFrequency_Type(Unsigned32):
    """Custom type pingCtlFrequency based on Unsigned32"""
    defaultValue = 0


_PingCtlFrequency_Type.__name__ = "Unsigned32"
_PingCtlFrequency_Object = MibTableColumn
pingCtlFrequency = _PingCtlFrequency_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 10),
    _PingCtlFrequency_Type()
)
pingCtlFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlFrequency.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlFrequency.setUnits("seconds")
if mibBuilder.loadTexts:
    pingCtlFrequency.setDescription("The number of seconds to wait before repeating a ping test as defined by the value of the various objects in the corresponding row. A single ping test consists of a series of ping probes. The number of probes is determined by the value of the corresponding pingCtlProbeCount object. After a single test completes the number of seconds as defined by the value of pingCtlFrequency MUST elapse before the next ping test is started. A value of 0 for this object implies that the test as defined by the corresponding entry will not be repeated.")


class _PingCtlMaxRows_Type(Unsigned32):
    """Custom type pingCtlMaxRows based on Unsigned32"""
    defaultValue = 50


_PingCtlMaxRows_Type.__name__ = "Unsigned32"
_PingCtlMaxRows_Object = MibTableColumn
pingCtlMaxRows = _PingCtlMaxRows_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 11),
    _PingCtlMaxRows_Type()
)
pingCtlMaxRows.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlMaxRows.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlMaxRows.setUnits("rows")
if mibBuilder.loadTexts:
    pingCtlMaxRows.setDescription("The maximum number of entries allowed in the pingProbeHistoryTable. An implementation of this MIB will remove the oldest entry in the pingProbeHistoryTable to allow the addition of an new entry once the number of rows in the pingProbeHistoryTable reaches this value. Old entries are not removed when a new test is started. Entries are added to the pingProbeHistoryTable until pingCtlMaxRows is reached before entries begin to be removed. A value of 0 for this object disables creation of pingProbeHistoryTable entries.")


class _PingCtlStorageType_Type(StorageType):
    """Custom type pingCtlStorageType based on StorageType"""
    defaultValue = 3


_PingCtlStorageType_Type.__name__ = "StorageType"
_PingCtlStorageType_Object = MibTableColumn
pingCtlStorageType = _PingCtlStorageType_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 12),
    _PingCtlStorageType_Type()
)
pingCtlStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlStorageType.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")


class _PingCtlTrapGeneration_Type(Bits):
    """Custom type pingCtlTrapGeneration based on Bits"""
    namedValues = NamedValues(
        *(("probeFailure", 0),
          ("testFailure", 1),
          ("testCompletion", 2))
    )

_PingCtlTrapGeneration_Type.__name__ = "Bits"
_PingCtlTrapGeneration_Object = MibTableColumn
pingCtlTrapGeneration = _PingCtlTrapGeneration_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 13),
    _PingCtlTrapGeneration_Type()
)
pingCtlTrapGeneration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlTrapGeneration.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlTrapGeneration.setDescription("The value of this object determines when and if to generate a notification for this entry: probeFailure(0) - Generate a pingProbeFailed notification subject to the value of pingCtlTrapProbeFailureFilter. The object pingCtlTrapProbeFailureFilter can be used to specify the number of successive probe failures that are required before a pingProbeFailed notification can be generated. testFailure(1) - Generate a pingTestFailed notification. In this instance the object pingCtlTrapTestFailureFilter can be used to determine the number of probe failures that signal when a test fails. testCompletion(2) - Generate a pingTestCompleted notification. The value of this object defaults to zero, indicating that none of the above options have been selected.")


class _PingCtlTrapProbeFailureFilter_Type(Unsigned32):
    """Custom type pingCtlTrapProbeFailureFilter based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_PingCtlTrapProbeFailureFilter_Type.__name__ = "Unsigned32"
_PingCtlTrapProbeFailureFilter_Object = MibTableColumn
pingCtlTrapProbeFailureFilter = _PingCtlTrapProbeFailureFilter_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 14),
    _PingCtlTrapProbeFailureFilter_Type()
)
pingCtlTrapProbeFailureFilter.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlTrapProbeFailureFilter.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlTrapProbeFailureFilter.setDescription("The value of this object is used to determine when to generate a pingProbeFailed NOTIFICATION. Setting pingCtlTrapGeneration to probeFailure(0) implies that a pingProbeFailed NOTIFICATION is generated only when the number of successive probe failures as indicated by the value of pingCtlTrapPrbefailureFilter fail within a given ping test.")


class _PingCtlTrapTestFailureFilter_Type(Unsigned32):
    """Custom type pingCtlTrapTestFailureFilter based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_PingCtlTrapTestFailureFilter_Type.__name__ = "Unsigned32"
_PingCtlTrapTestFailureFilter_Object = MibTableColumn
pingCtlTrapTestFailureFilter = _PingCtlTrapTestFailureFilter_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 15),
    _PingCtlTrapTestFailureFilter_Type()
)
pingCtlTrapTestFailureFilter.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlTrapTestFailureFilter.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlTrapTestFailureFilter.setDescription("The value of this object is used to determine when to generate a pingTestFailed NOTIFICATION. Setting pingCtlTrapGeneration to testFailure(1) implies that a pingTestFailed NOTIFICATION is generated only when the number of ping failures within a test exceed the value of pingCtlTrapTestFailureFilter.")


class _PingCtlType_Type(ObjectIdentifier):
    """Custom type pingCtlType based on ObjectIdentifier"""
    defaultValue = (1, 3, 6, 1, 2, 1, 80, 3, 1)


_PingCtlType_Type.__name__ = "ObjectIdentifier"
_PingCtlType_Object = MibTableColumn
pingCtlType = _PingCtlType_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 16),
    _PingCtlType_Type()
)
pingCtlType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlType.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlType.setDescription("The value of this object is used to either report or select the implementation method to be used for calculating a ping response time. The value of this object MAY be selected from pingImplementationTypeDomains. Additional implementation types SHOULD be allocated as required by implementers of the DISMAN-PING-MIB under their enterprise specific registration point and not beneath pingImplementationTypeDomains.")


class _PingCtlDescr_Type(SnmpAdminString):
    """Custom type pingCtlDescr based on SnmpAdminString"""
    defaultHexValue = "00"


_PingCtlDescr_Type.__name__ = "SnmpAdminString"
_PingCtlDescr_Object = MibTableColumn
pingCtlDescr = _PingCtlDescr_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 17),
    _PingCtlDescr_Type()
)
pingCtlDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlDescr.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlDescr.setDescription("The purpose of this object is to provide a descriptive name of the remote ping test.")


class _PingCtlSourceAddressType_Type(InetAddressType):
    """Custom type pingCtlSourceAddressType based on InetAddressType"""
    defaultValue = 1


_PingCtlSourceAddressType_Type.__name__ = "InetAddressType"
_PingCtlSourceAddressType_Object = MibTableColumn
pingCtlSourceAddressType = _PingCtlSourceAddressType_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 18),
    _PingCtlSourceAddressType_Type()
)
pingCtlSourceAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlSourceAddressType.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlSourceAddressType.setDescription("Specifies the type of the source address, pingCtlSourceAddress, to be used at a remote host when performing a ping operation.")


class _PingCtlSourceAddress_Type(InetAddress):
    """Custom type pingCtlSourceAddress based on InetAddress"""
    defaultHexValue = ""


_PingCtlSourceAddress_Type.__name__ = "InetAddress"
_PingCtlSourceAddress_Object = MibTableColumn
pingCtlSourceAddress = _PingCtlSourceAddress_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 19),
    _PingCtlSourceAddress_Type()
)
pingCtlSourceAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlSourceAddress.setDescription("Use the specified IP address (which must be given in numeric form, not as a hostname) as the source address in outgoing probe packets. On hosts with more than one IP address, this option can be used to force the source address to be something other than the primary IP address of the interface the probe packet is sent on. If the IP address is not one of this machine's interface addresses, an error is returned and nothing is sent. A zero length octet string value for this object disables source address specification. The address type (InetAddressType) that relates to this object is specified by the corresponding value of pingCtlSourceAddressType.")


class _PingCtlIfIndex_Type(InterfaceIndexOrZero):
    """Custom type pingCtlIfIndex based on InterfaceIndexOrZero"""
    defaultValue = 0


_PingCtlIfIndex_Type.__name__ = "InterfaceIndexOrZero"
_PingCtlIfIndex_Object = MibTableColumn
pingCtlIfIndex = _PingCtlIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 20),
    _PingCtlIfIndex_Type()
)
pingCtlIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlIfIndex.setDescription("Setting this object to an interface's ifIndex prior to starting a remote ping operation directs the ping probes to be transmitted over the specified interface. A value of zero for this object means that this option is not enabled.")


class _PingCtlByPassRouteTable_Type(TruthValue):
    """Custom type pingCtlByPassRouteTable based on TruthValue"""
    defaultValue = 2


_PingCtlByPassRouteTable_Type.__name__ = "TruthValue"
_PingCtlByPassRouteTable_Object = MibTableColumn
pingCtlByPassRouteTable = _PingCtlByPassRouteTable_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 21),
    _PingCtlByPassRouteTable_Type()
)
pingCtlByPassRouteTable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlByPassRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlByPassRouteTable.setDescription("The purpose of this object is to optionally enable bypassing the route table. If enabled, the remote host will bypass the normal routing tables and send directly to a host on an attached network. If the host is not on a directly-attached network, an error is returned. This option can be used to perform the ping operation to a local host through an interface that has no route defined (e.g., after the interface was dropped by routed).")


class _PingCtlDSField_Type(Unsigned32):
    """Custom type pingCtlDSField based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PingCtlDSField_Type.__name__ = "Unsigned32"
_PingCtlDSField_Object = MibTableColumn
pingCtlDSField = _PingCtlDSField_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 22),
    _PingCtlDSField_Type()
)
pingCtlDSField.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlDSField.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlDSField.setReference("Refer to RFC 2474 for the definition of the Differentiated Services Field and to RFC 1812 Section 5.3.2 for Type of Service (TOS).")
if mibBuilder.loadTexts:
    pingCtlDSField.setDescription("Specifies the value to store in the Differentiated Services (DS) Field in the IP packet used to encapsulate the ping probe. The DS Field is defined as the Type of Service (TOS) octet in a IPv4 header or as the Traffic Class octet in a IPv6 header. The value of this object must be a decimal integer in the range from 0 to 255. This option can be used to determine what effect an explicit DS Field setting has on a ping response. Not all values are legal or meaningful. A value of 0 means that the function represented by this option is not supported. DS Field usage is often not supported by IP implementations and not all values are supported. Refer to RFC 2474 for guidance on usage of this field.")
_PingCtlRowStatus_Type = RowStatus
_PingCtlRowStatus_Object = MibTableColumn
pingCtlRowStatus = _PingCtlRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 2, 1, 23),
    _PingCtlRowStatus_Type()
)
pingCtlRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pingCtlRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    pingCtlRowStatus.setReference("See definition of RowStatus in RFC 2579, 'Textual Conventions for SMIv2.'")
if mibBuilder.loadTexts:
    pingCtlRowStatus.setDescription("This object allows entries to be created and deleted in the pingCtlTable. Deletion of an entry in this table results in all corresponding (same pingCtlOwnerIndex and pingCtlTestName index values) pingResultsTable and pingProbeHistoryTable entries being deleted. A value MUST be specified for pingCtlTargetAddress prior to a transition to active(1) state being accepted. Activation of a remote ping operation is controlled via pingCtlAdminStatus and not by changing this object's value to active(1). Transitions in and out of active(1) state are not allowed while an entry's pingResultsOperStatus is active(1) with the exception that deletion of an entry in this table by setting its RowStatus object to destroy(6) will stop an active ping operation. The operational state of a ping operation can be determined by examination of its pingResultsOperStatus object.")
_PingResultsTable_Object = MibTable
pingResultsTable = _PingResultsTable_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3)
)
if mibBuilder.loadTexts:
    pingResultsTable.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsTable.setDescription("Defines the Ping Results Table for providing the capability of performing ping operations at a remote host. The results of these operations are stored in the pingResultsTable and the pingPastProbeTable. An entry is added to the pingResultsTable when an pingCtlEntry is started by successful transition of its pingCtlAdminStatus object to enabled(1). An entry is removed from the pingResultsTable when its corresponding pingCtlEntry is deleted.")
_PingResultsEntry_Object = MibTableRow
pingResultsEntry = _PingResultsEntry_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1)
)
pingResultsEntry.setIndexNames(
    (0, "DISMAN-PING-MIB", "pingCtlOwnerIndex"),
    (0, "DISMAN-PING-MIB", "pingCtlTestName"),
)
if mibBuilder.loadTexts:
    pingResultsEntry.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsEntry.setDescription("Defines an entry in the pingResultsTable. The pingResultsTable has the same indexing as the pingCtlTable in order for a pingResultsEntry to correspond to the pingCtlEntry that caused it to be created.")


class _PingResultsOperStatus_Type(Integer32):
    """Custom type pingResultsOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_PingResultsOperStatus_Type.__name__ = "Integer32"
_PingResultsOperStatus_Object = MibTableColumn
pingResultsOperStatus = _PingResultsOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 1),
    _PingResultsOperStatus_Type()
)
pingResultsOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsOperStatus.setDescription("Reflects the operational state of a pingCtlEntry: enabled(1) - Test is active. disabled(2) - Test has stopped.")


class _PingResultsIpTargetAddressType_Type(InetAddressType):
    """Custom type pingResultsIpTargetAddressType based on InetAddressType"""
    defaultValue = 0


_PingResultsIpTargetAddressType_Type.__name__ = "InetAddressType"
_PingResultsIpTargetAddressType_Object = MibTableColumn
pingResultsIpTargetAddressType = _PingResultsIpTargetAddressType_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 2),
    _PingResultsIpTargetAddressType_Type()
)
pingResultsIpTargetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsIpTargetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsIpTargetAddressType.setDescription("This objects indicates the type of address stored in the corresponding pingResultsIpTargetAddress object.")


class _PingResultsIpTargetAddress_Type(InetAddress):
    """Custom type pingResultsIpTargetAddress based on InetAddress"""
    defaultHexValue = ""


_PingResultsIpTargetAddress_Type.__name__ = "InetAddress"
_PingResultsIpTargetAddress_Object = MibTableColumn
pingResultsIpTargetAddress = _PingResultsIpTargetAddress_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 3),
    _PingResultsIpTargetAddress_Type()
)
pingResultsIpTargetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsIpTargetAddress.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsIpTargetAddress.setDescription("This objects reports the IP address associated with a pingCtlTargetAddress value when the destination address is specified as a DNS name. The value of this object should be a zero length octet string when a DNS name is not specified or when a specified DNS name fails to resolve.")
_PingResultsMinRtt_Type = Unsigned32
_PingResultsMinRtt_Object = MibTableColumn
pingResultsMinRtt = _PingResultsMinRtt_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 4),
    _PingResultsMinRtt_Type()
)
pingResultsMinRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsMinRtt.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsMinRtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pingResultsMinRtt.setDescription("The minimum ping round-trip-time (RTT) received. A value of 0 for this object implies that no RTT has been received.")
_PingResultsMaxRtt_Type = Unsigned32
_PingResultsMaxRtt_Object = MibTableColumn
pingResultsMaxRtt = _PingResultsMaxRtt_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 5),
    _PingResultsMaxRtt_Type()
)
pingResultsMaxRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsMaxRtt.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsMaxRtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pingResultsMaxRtt.setDescription("The maximum ping round-trip-time (RTT) received. A value of 0 for this object implies that no RTT has been received.")
_PingResultsAverageRtt_Type = Unsigned32
_PingResultsAverageRtt_Object = MibTableColumn
pingResultsAverageRtt = _PingResultsAverageRtt_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 6),
    _PingResultsAverageRtt_Type()
)
pingResultsAverageRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsAverageRtt.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsAverageRtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pingResultsAverageRtt.setDescription("The current average ping round-trip-time (RTT).")
_PingResultsProbeResponses_Type = Unsigned32
_PingResultsProbeResponses_Object = MibTableColumn
pingResultsProbeResponses = _PingResultsProbeResponses_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 7),
    _PingResultsProbeResponses_Type()
)
pingResultsProbeResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsProbeResponses.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsProbeResponses.setUnits("responses")
if mibBuilder.loadTexts:
    pingResultsProbeResponses.setDescription("Number of responses received for the corresponding pingCtlEntry and pingResultsEntry. The value of this object MUST be reported as 0 when no probe responses have been received.")
_PingResultsSentProbes_Type = Unsigned32
_PingResultsSentProbes_Object = MibTableColumn
pingResultsSentProbes = _PingResultsSentProbes_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 8),
    _PingResultsSentProbes_Type()
)
pingResultsSentProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsSentProbes.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsSentProbes.setUnits("probes")
if mibBuilder.loadTexts:
    pingResultsSentProbes.setDescription("The value of this object reflects the number of probes sent for the corresponding pingCtlEntry and pingResultsEntry. The value of this object MUST be reported as 0 when no probes have been sent.")
_PingResultsRttSumOfSquares_Type = Unsigned32
_PingResultsRttSumOfSquares_Object = MibTableColumn
pingResultsRttSumOfSquares = _PingResultsRttSumOfSquares_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 9),
    _PingResultsRttSumOfSquares_Type()
)
pingResultsRttSumOfSquares.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsRttSumOfSquares.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsRttSumOfSquares.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pingResultsRttSumOfSquares.setDescription("This object contains the sum of the squares for all ping responses received. Its purpose is to enable standard deviation calculation. The value of this object MUST be reported as 0 when no ping responses have been received.")
_PingResultsLastGoodProbe_Type = DateAndTime
_PingResultsLastGoodProbe_Object = MibTableColumn
pingResultsLastGoodProbe = _PingResultsLastGoodProbe_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 3, 1, 10),
    _PingResultsLastGoodProbe_Type()
)
pingResultsLastGoodProbe.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingResultsLastGoodProbe.setStatus("current")
if mibBuilder.loadTexts:
    pingResultsLastGoodProbe.setDescription("Date and time when the last response was received for a probe.")
_PingProbeHistoryTable_Object = MibTable
pingProbeHistoryTable = _PingProbeHistoryTable_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 4)
)
if mibBuilder.loadTexts:
    pingProbeHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    pingProbeHistoryTable.setDescription("Defines a table for storing the results of a ping operation. Entries in this table are limited by the value of the corresponding pingCtlMaxRows object. An entry in this table is created when the result of a ping probe is determined. The initial 2 instance identifier index values identify the pingCtlEntry that a probe result (pingProbeHistoryEntry) belongs to. An entry is removed from this table when its corresponding pingCtlEntry is deleted. An implementation of this MIB will remove the oldest entry in the pingProbeHistoryTable to allow the addition of an new entry once the number of rows in the pingProbeHistoryTable reaches the value specified by pingCtlMaxRows.")
_PingProbeHistoryEntry_Object = MibTableRow
pingProbeHistoryEntry = _PingProbeHistoryEntry_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 4, 1)
)
pingProbeHistoryEntry.setIndexNames(
    (0, "DISMAN-PING-MIB", "pingCtlOwnerIndex"),
    (0, "DISMAN-PING-MIB", "pingCtlTestName"),
    (0, "DISMAN-PING-MIB", "pingProbeHistoryIndex"),
)
if mibBuilder.loadTexts:
    pingProbeHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    pingProbeHistoryEntry.setDescription("Defines an entry in the pingProbeHistoryTable. The first two index elements identify the pingCtlEntry that a pingProbeHistoryEntry belongs to. The third index element selects a single probe result.")


class _PingProbeHistoryIndex_Type(Unsigned32):
    """Custom type pingProbeHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_PingProbeHistoryIndex_Type.__name__ = "Unsigned32"
_PingProbeHistoryIndex_Object = MibTableColumn
pingProbeHistoryIndex = _PingProbeHistoryIndex_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 4, 1, 1),
    _PingProbeHistoryIndex_Type()
)
pingProbeHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pingProbeHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    pingProbeHistoryIndex.setDescription("An entry in this table is created when the result of a ping probe is determined. The initial 2 instance identifier index values identify the pingCtlEntry that a probe result (pingProbeHistoryEntry) belongs to. An implementation MUST start assigning pingProbeHistoryIndex values at 1 and wrap after exceeding the maximum possible value as defined by the limit of this object ('ffffffff'h).")
_PingProbeHistoryResponse_Type = Unsigned32
_PingProbeHistoryResponse_Object = MibTableColumn
pingProbeHistoryResponse = _PingProbeHistoryResponse_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 4, 1, 2),
    _PingProbeHistoryResponse_Type()
)
pingProbeHistoryResponse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingProbeHistoryResponse.setStatus("current")
if mibBuilder.loadTexts:
    pingProbeHistoryResponse.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pingProbeHistoryResponse.setDescription("The amount of time measured in milliseconds from when a probe was sent to when its response was received or when it timed out. The value of this object is reported as 0 when it is not possible to transmit a probe.")
_PingProbeHistoryStatus_Type = OperationResponseStatus
_PingProbeHistoryStatus_Object = MibTableColumn
pingProbeHistoryStatus = _PingProbeHistoryStatus_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 4, 1, 3),
    _PingProbeHistoryStatus_Type()
)
pingProbeHistoryStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingProbeHistoryStatus.setStatus("current")
if mibBuilder.loadTexts:
    pingProbeHistoryStatus.setDescription("The result of a particular probe done by a remote host.")
_PingProbeHistoryLastRC_Type = Integer32
_PingProbeHistoryLastRC_Object = MibTableColumn
pingProbeHistoryLastRC = _PingProbeHistoryLastRC_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 4, 1, 4),
    _PingProbeHistoryLastRC_Type()
)
pingProbeHistoryLastRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingProbeHistoryLastRC.setStatus("current")
if mibBuilder.loadTexts:
    pingProbeHistoryLastRC.setDescription("The last implementation method specific reply code received. If the ICMP Echo capability is being used then a successful probe ends when an ICMP response is received that contains the code ICMP_ECHOREPLY(0). The ICMP responses are defined normally in the ip_icmp include file.")
_PingProbeHistoryTime_Type = DateAndTime
_PingProbeHistoryTime_Object = MibTableColumn
pingProbeHistoryTime = _PingProbeHistoryTime_Object(
    (1, 3, 6, 1, 2, 1, 80, 1, 4, 1, 5),
    _PingProbeHistoryTime_Type()
)
pingProbeHistoryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pingProbeHistoryTime.setStatus("current")
if mibBuilder.loadTexts:
    pingProbeHistoryTime.setDescription("Timestamp for when this probe result was determined.")
_PingConformance_ObjectIdentity = ObjectIdentity
pingConformance = _PingConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 2)
)
_PingCompliances_ObjectIdentity = ObjectIdentity
pingCompliances = _PingCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 2, 1)
)
_PingGroups_ObjectIdentity = ObjectIdentity
pingGroups = _PingGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 2, 2)
)
_PingImplementationTypeDomains_ObjectIdentity = ObjectIdentity
pingImplementationTypeDomains = _PingImplementationTypeDomains_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 3)
)
_PingIcmpEcho_ObjectIdentity = ObjectIdentity
pingIcmpEcho = _PingIcmpEcho_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 3, 1)
)
if mibBuilder.loadTexts:
    pingIcmpEcho.setStatus("current")
if mibBuilder.loadTexts:
    pingIcmpEcho.setDescription("Indicates that an implementation is using the Internet Control Message Protocol (ICMP) 'ECHO' facility.")
_PingUdpEcho_ObjectIdentity = ObjectIdentity
pingUdpEcho = _PingUdpEcho_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 3, 2)
)
if mibBuilder.loadTexts:
    pingUdpEcho.setStatus("current")
if mibBuilder.loadTexts:
    pingUdpEcho.setReference("RFC 862, 'Echo Protocol'.")
if mibBuilder.loadTexts:
    pingUdpEcho.setDescription("Indicates that an implementation is using the UDP echo port (7).")
_PingSnmpQuery_ObjectIdentity = ObjectIdentity
pingSnmpQuery = _PingSnmpQuery_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 3, 3)
)
if mibBuilder.loadTexts:
    pingSnmpQuery.setStatus("current")
if mibBuilder.loadTexts:
    pingSnmpQuery.setDescription("Indicates that an implementation is an SNMP query to calculate a round trip time.")
_PingTcpConnectionAttempt_ObjectIdentity = ObjectIdentity
pingTcpConnectionAttempt = _PingTcpConnectionAttempt_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 80, 3, 4)
)
if mibBuilder.loadTexts:
    pingTcpConnectionAttempt.setStatus("current")
if mibBuilder.loadTexts:
    pingTcpConnectionAttempt.setDescription("Indicates that an implementation is attempting to connect to a TCP port in order to calculate a round trip time.")

# Managed Objects groups

pingGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 80, 2, 2, 1)
)
pingGroup.setObjects(
      *(("DISMAN-PING-MIB", "pingMaxConcurrentRequests"),
        ("DISMAN-PING-MIB", "pingCtlTargetAddressType"),
        ("DISMAN-PING-MIB", "pingCtlTargetAddress"),
        ("DISMAN-PING-MIB", "pingCtlDataSize"),
        ("DISMAN-PING-MIB", "pingCtlTimeOut"),
        ("DISMAN-PING-MIB", "pingCtlProbeCount"),
        ("DISMAN-PING-MIB", "pingCtlAdminStatus"),
        ("DISMAN-PING-MIB", "pingCtlDataFill"),
        ("DISMAN-PING-MIB", "pingCtlFrequency"),
        ("DISMAN-PING-MIB", "pingCtlMaxRows"),
        ("DISMAN-PING-MIB", "pingCtlStorageType"),
        ("DISMAN-PING-MIB", "pingCtlTrapGeneration"),
        ("DISMAN-PING-MIB", "pingCtlTrapProbeFailureFilter"),
        ("DISMAN-PING-MIB", "pingCtlTrapTestFailureFilter"),
        ("DISMAN-PING-MIB", "pingCtlType"),
        ("DISMAN-PING-MIB", "pingCtlDescr"),
        ("DISMAN-PING-MIB", "pingCtlByPassRouteTable"),
        ("DISMAN-PING-MIB", "pingCtlSourceAddressType"),
        ("DISMAN-PING-MIB", "pingCtlSourceAddress"),
        ("DISMAN-PING-MIB", "pingCtlIfIndex"),
        ("DISMAN-PING-MIB", "pingCtlDSField"),
        ("DISMAN-PING-MIB", "pingCtlRowStatus"),
        ("DISMAN-PING-MIB", "pingResultsOperStatus"),
        ("DISMAN-PING-MIB", "pingResultsIpTargetAddressType"),
        ("DISMAN-PING-MIB", "pingResultsIpTargetAddress"),
        ("DISMAN-PING-MIB", "pingResultsMinRtt"),
        ("DISMAN-PING-MIB", "pingResultsMaxRtt"),
        ("DISMAN-PING-MIB", "pingResultsAverageRtt"),
        ("DISMAN-PING-MIB", "pingResultsProbeResponses"),
        ("DISMAN-PING-MIB", "pingResultsSentProbes"),
        ("DISMAN-PING-MIB", "pingResultsRttSumOfSquares"),
        ("DISMAN-PING-MIB", "pingProbeHistoryResponse"),
        ("DISMAN-PING-MIB", "pingProbeHistoryStatus"),
        ("DISMAN-PING-MIB", "pingProbeHistoryLastRC"))
)
if mibBuilder.loadTexts:
    pingGroup.setStatus("current")
if mibBuilder.loadTexts:
    pingGroup.setDescription("The group of objects that comprise the remote ping capability.")

pingTimeStampGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 80, 2, 2, 2)
)
pingTimeStampGroup.setObjects(
      *(("DISMAN-PING-MIB", "pingResultsLastGoodProbe"),
        ("DISMAN-PING-MIB", "pingProbeHistoryTime"))
)
if mibBuilder.loadTexts:
    pingTimeStampGroup.setStatus("current")
if mibBuilder.loadTexts:
    pingTimeStampGroup.setDescription("The group of DateAndTime objects.")


# Notification objects

pingProbeFailed = NotificationType(
    (1, 3, 6, 1, 2, 1, 80, 0, 1)
)
pingProbeFailed.setObjects(
      *(("DISMAN-PING-MIB", "pingCtlTargetAddressType"),
        ("DISMAN-PING-MIB", "pingCtlTargetAddress"),
        ("DISMAN-PING-MIB", "pingResultsOperStatus"),
        ("DISMAN-PING-MIB", "pingResultsIpTargetAddressType"),
        ("DISMAN-PING-MIB", "pingResultsIpTargetAddress"),
        ("DISMAN-PING-MIB", "pingResultsMinRtt"),
        ("DISMAN-PING-MIB", "pingResultsMaxRtt"),
        ("DISMAN-PING-MIB", "pingResultsAverageRtt"),
        ("DISMAN-PING-MIB", "pingResultsProbeResponses"),
        ("DISMAN-PING-MIB", "pingResultsSentProbes"),
        ("DISMAN-PING-MIB", "pingResultsRttSumOfSquares"),
        ("DISMAN-PING-MIB", "pingResultsLastGoodProbe"))
)
if mibBuilder.loadTexts:
    pingProbeFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pingProbeFailed.setDescription("Generated when a probe failure is detected when the corresponding pingCtlTrapGeneration object is set to probeFailure(0) subject to the value of pingCtlTrapProbeFailureFilter. The object pingCtlTrapProbeFailureFilter can be used to specify the number of successive probe failures that are required before this notification can be generated.")

pingTestFailed = NotificationType(
    (1, 3, 6, 1, 2, 1, 80, 0, 2)
)
pingTestFailed.setObjects(
      *(("DISMAN-PING-MIB", "pingCtlTargetAddressType"),
        ("DISMAN-PING-MIB", "pingCtlTargetAddress"),
        ("DISMAN-PING-MIB", "pingResultsOperStatus"),
        ("DISMAN-PING-MIB", "pingResultsIpTargetAddressType"),
        ("DISMAN-PING-MIB", "pingResultsIpTargetAddress"),
        ("DISMAN-PING-MIB", "pingResultsMinRtt"),
        ("DISMAN-PING-MIB", "pingResultsMaxRtt"),
        ("DISMAN-PING-MIB", "pingResultsAverageRtt"),
        ("DISMAN-PING-MIB", "pingResultsProbeResponses"),
        ("DISMAN-PING-MIB", "pingResultsSentProbes"),
        ("DISMAN-PING-MIB", "pingResultsRttSumOfSquares"),
        ("DISMAN-PING-MIB", "pingResultsLastGoodProbe"))
)
if mibBuilder.loadTexts:
    pingTestFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pingTestFailed.setDescription("Generated when a ping test is determined to have failed when the corresponding pingCtlTrapGeneration object is set to testFailure(1). In this instance pingCtlTrapTestFailureFilter should specify the number of probes in a test required to have failed in order to consider the test as failed.")

pingTestCompleted = NotificationType(
    (1, 3, 6, 1, 2, 1, 80, 0, 3)
)
pingTestCompleted.setObjects(
      *(("DISMAN-PING-MIB", "pingCtlTargetAddressType"),
        ("DISMAN-PING-MIB", "pingCtlTargetAddress"),
        ("DISMAN-PING-MIB", "pingResultsOperStatus"),
        ("DISMAN-PING-MIB", "pingResultsIpTargetAddressType"),
        ("DISMAN-PING-MIB", "pingResultsIpTargetAddress"),
        ("DISMAN-PING-MIB", "pingResultsMinRtt"),
        ("DISMAN-PING-MIB", "pingResultsMaxRtt"),
        ("DISMAN-PING-MIB", "pingResultsAverageRtt"),
        ("DISMAN-PING-MIB", "pingResultsProbeResponses"),
        ("DISMAN-PING-MIB", "pingResultsSentProbes"),
        ("DISMAN-PING-MIB", "pingResultsRttSumOfSquares"),
        ("DISMAN-PING-MIB", "pingResultsLastGoodProbe"))
)
if mibBuilder.loadTexts:
    pingTestCompleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pingTestCompleted.setDescription("Generated at the completion of a ping test when the corresponding pingCtlTrapGeneration object is set to testCompletion(4).")


# Notifications groups

pingNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 80, 2, 2, 3)
)
pingNotificationsGroup.setObjects(
      *(("DISMAN-PING-MIB", "pingProbeFailed"),
        ("DISMAN-PING-MIB", "pingTestFailed"),
        ("DISMAN-PING-MIB", "pingTestCompleted"))
)
if mibBuilder.loadTexts:
    pingNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pingNotificationsGroup.setDescription("The notification which are required to be supported by implementations of this MIB.")


# Agent capabilities


# Module compliance

pingCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 80, 2, 1, 1)
)
pingCompliance.setObjects(
      *(("DISMAN-PING-MIB", "pingGroup"),
        ("DISMAN-PING-MIB", "pingNotificationsGroup"),
        ("DISMAN-PING-MIB", "pingTimeStampGroup"))
)
if mibBuilder.loadTexts:
    pingCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pingCompliance.setDescription("The compliance statement for the DISMAN-PING-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DISMAN-PING-MIB",
    **{"OperationResponseStatus": OperationResponseStatus,
       "pingMIB": pingMIB,
       "pingNotifications": pingNotifications,
       "pingProbeFailed": pingProbeFailed,
       "pingTestFailed": pingTestFailed,
       "pingTestCompleted": pingTestCompleted,
       "pingObjects": pingObjects,
       "pingMaxConcurrentRequests": pingMaxConcurrentRequests,
       "pingCtlTable": pingCtlTable,
       "pingCtlEntry": pingCtlEntry,
       "pingCtlOwnerIndex": pingCtlOwnerIndex,
       "pingCtlTestName": pingCtlTestName,
       "pingCtlTargetAddressType": pingCtlTargetAddressType,
       "pingCtlTargetAddress": pingCtlTargetAddress,
       "pingCtlDataSize": pingCtlDataSize,
       "pingCtlTimeOut": pingCtlTimeOut,
       "pingCtlProbeCount": pingCtlProbeCount,
       "pingCtlAdminStatus": pingCtlAdminStatus,
       "pingCtlDataFill": pingCtlDataFill,
       "pingCtlFrequency": pingCtlFrequency,
       "pingCtlMaxRows": pingCtlMaxRows,
       "pingCtlStorageType": pingCtlStorageType,
       "pingCtlTrapGeneration": pingCtlTrapGeneration,
       "pingCtlTrapProbeFailureFilter": pingCtlTrapProbeFailureFilter,
       "pingCtlTrapTestFailureFilter": pingCtlTrapTestFailureFilter,
       "pingCtlType": pingCtlType,
       "pingCtlDescr": pingCtlDescr,
       "pingCtlSourceAddressType": pingCtlSourceAddressType,
       "pingCtlSourceAddress": pingCtlSourceAddress,
       "pingCtlIfIndex": pingCtlIfIndex,
       "pingCtlByPassRouteTable": pingCtlByPassRouteTable,
       "pingCtlDSField": pingCtlDSField,
       "pingCtlRowStatus": pingCtlRowStatus,
       "pingResultsTable": pingResultsTable,
       "pingResultsEntry": pingResultsEntry,
       "pingResultsOperStatus": pingResultsOperStatus,
       "pingResultsIpTargetAddressType": pingResultsIpTargetAddressType,
       "pingResultsIpTargetAddress": pingResultsIpTargetAddress,
       "pingResultsMinRtt": pingResultsMinRtt,
       "pingResultsMaxRtt": pingResultsMaxRtt,
       "pingResultsAverageRtt": pingResultsAverageRtt,
       "pingResultsProbeResponses": pingResultsProbeResponses,
       "pingResultsSentProbes": pingResultsSentProbes,
       "pingResultsRttSumOfSquares": pingResultsRttSumOfSquares,
       "pingResultsLastGoodProbe": pingResultsLastGoodProbe,
       "pingProbeHistoryTable": pingProbeHistoryTable,
       "pingProbeHistoryEntry": pingProbeHistoryEntry,
       "pingProbeHistoryIndex": pingProbeHistoryIndex,
       "pingProbeHistoryResponse": pingProbeHistoryResponse,
       "pingProbeHistoryStatus": pingProbeHistoryStatus,
       "pingProbeHistoryLastRC": pingProbeHistoryLastRC,
       "pingProbeHistoryTime": pingProbeHistoryTime,
       "pingConformance": pingConformance,
       "pingCompliances": pingCompliances,
       "pingCompliance": pingCompliance,
       "pingGroups": pingGroups,
       "pingGroup": pingGroup,
       "pingTimeStampGroup": pingTimeStampGroup,
       "pingNotificationsGroup": pingNotificationsGroup,
       "pingImplementationTypeDomains": pingImplementationTypeDomains,
       "pingIcmpEcho": pingIcmpEcho,
       "pingUdpEcho": pingUdpEcho,
       "pingSnmpQuery": pingSnmpQuery,
       "pingTcpConnectionAttempt": pingTcpConnectionAttempt}
)
