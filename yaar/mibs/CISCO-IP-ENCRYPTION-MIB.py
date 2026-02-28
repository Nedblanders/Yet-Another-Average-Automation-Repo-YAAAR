# SNMP MIB module (CISCO-IP-ENCRYPTION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-ENCRYPTION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:36:38 2026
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

(OwnerString,) = mibBuilder.importSymbols(
    "IF-MIB",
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

ciscoIpEncryptionMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52)
)
if mibBuilder.loadTexts:
    ciscoIpEncryptionMIB.setLastUpdated("9508150000Z")
if mibBuilder.loadTexts:
    ciscoIpEncryptionMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpEncryptionMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpEncryptionMIB.setDescription("Used to manage the encryption feature.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIpEncryptionMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpEncryptionMIBObjects = _CiscoIpEncryptionMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1)
)
_CieConfig_ObjectIdentity = ObjectIdentity
cieConfig = _CieConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 1)
)


class _CieConfiguredAlgorithms_Type(OctetString):
    """Custom type cieConfiguredAlgorithms based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_CieConfiguredAlgorithms_Type.__name__ = "OctetString"
_CieConfiguredAlgorithms_Object = MibScalar
cieConfiguredAlgorithms = _CieConfiguredAlgorithms_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 1, 1),
    _CieConfiguredAlgorithms_Type()
)
cieConfiguredAlgorithms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieConfiguredAlgorithms.setStatus("current")
if mibBuilder.loadTexts:
    cieConfiguredAlgorithms.setDescription("Type of encryption configured on a particular router, encoded as a bit-string. A router can support multiple encryption algorithms i.e. 56 bit des with 8 bit cipher feedback AND 40 bit des with 64 bit cipher feedback. ")
_CieEncryptionKeyTimeout_Type = Integer32
_CieEncryptionKeyTimeout_Object = MibScalar
cieEncryptionKeyTimeout = _CieEncryptionKeyTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 1, 2),
    _CieEncryptionKeyTimeout_Type()
)
cieEncryptionKeyTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieEncryptionKeyTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cieEncryptionKeyTimeout.setUnits("minutes")
if mibBuilder.loadTexts:
    cieEncryptionKeyTimeout.setDescription("Interval at which keys expire for a session and they are is re-negotiated.")
_CieNumberOfCryptoEngines_Type = Gauge32
_CieNumberOfCryptoEngines_Object = MibScalar
cieNumberOfCryptoEngines = _CieNumberOfCryptoEngines_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 1, 3),
    _CieNumberOfCryptoEngines_Type()
)
cieNumberOfCryptoEngines.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieNumberOfCryptoEngines.setStatus("current")
if mibBuilder.loadTexts:
    cieNumberOfCryptoEngines.setDescription("Total number of encryption engines.")
_CieEngineStatus_ObjectIdentity = ObjectIdentity
cieEngineStatus = _CieEngineStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 2)
)
_CieEngineStatusTable_Object = MibTable
cieEngineStatusTable = _CieEngineStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cieEngineStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cieEngineStatusTable.setDescription("A table describing status of all encryption engines present within the router.")
_CieEngineStatusEntry_Object = MibTableRow
cieEngineStatusEntry = _CieEngineStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 2, 1, 1)
)
cieEngineStatusEntry.setIndexNames(
    (0, "CISCO-IP-ENCRYPTION-MIB", "cieEngineID"),
)
if mibBuilder.loadTexts:
    cieEngineStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieEngineStatusEntry.setDescription("Each entry in this table describes public key associated with each engine, with its unique ID. In case of hardware assisted encryption each entry also describes status of encryption port adaptor.")


class _CieEngineID_Type(Integer32):
    """Custom type cieEngineID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CieEngineID_Type.__name__ = "Integer32"
_CieEngineID_Object = MibTableColumn
cieEngineID = _CieEngineID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 2, 1, 1, 1),
    _CieEngineID_Type()
)
cieEngineID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieEngineID.setStatus("current")
if mibBuilder.loadTexts:
    cieEngineID.setDescription("Unique value identifying the crypto engine, in case of RP and other software only platforms, this is the processor ID. In case of ESA, this will be a unique ID retrieved from ESA.")
_CieEngineCardIndex_Type = Integer32
_CieEngineCardIndex_Object = MibTableColumn
cieEngineCardIndex = _CieEngineCardIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 2, 1, 1, 2),
    _CieEngineCardIndex_Type()
)
cieEngineCardIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieEngineCardIndex.setStatus("current")
if mibBuilder.loadTexts:
    cieEngineCardIndex.setDescription("Corresponds to cardIndex in the chassis mib, if value is 0 then this is a software encryption engine.")


class _CieEnginePublicKey_Type(OctetString):
    """Custom type cieEnginePublicKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 1024),
    )


_CieEnginePublicKey_Type.__name__ = "OctetString"
_CieEnginePublicKey_Object = MibTableColumn
cieEnginePublicKey = _CieEnginePublicKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 2, 1, 1, 3),
    _CieEnginePublicKey_Type()
)
cieEnginePublicKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieEnginePublicKey.setStatus("current")
if mibBuilder.loadTexts:
    cieEnginePublicKey.setDescription("Public key for a particular crypto engine.")
_CieEsaTampered_Type = TruthValue
_CieEsaTampered_Object = MibTableColumn
cieEsaTampered = _CieEsaTampered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 2, 1, 1, 4),
    _CieEsaTampered_Type()
)
cieEsaTampered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieEsaTampered.setStatus("current")
if mibBuilder.loadTexts:
    cieEsaTampered.setDescription("Indicates whether encryption port adaptor has been tampered with. NOTE: This object is not present for software encryption engines.")
_CieEsaAuthenticated_Type = TruthValue
_CieEsaAuthenticated_Object = MibTableColumn
cieEsaAuthenticated = _CieEsaAuthenticated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 2, 1, 1, 5),
    _CieEsaAuthenticated_Type()
)
cieEsaAuthenticated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieEsaAuthenticated.setStatus("current")
if mibBuilder.loadTexts:
    cieEsaAuthenticated.setDescription("Indicates whether encryption port adaptor has been properly authenticated for this router. NOTE: This object is not present for software encryption engines.")


class _CieEsaMode_Type(Integer32):
    """Custom type cieEsaMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enableActive", 1),
          ("boot", 2),
          ("error", 3))
    )


_CieEsaMode_Type.__name__ = "Integer32"
_CieEsaMode_Object = MibTableColumn
cieEsaMode = _CieEsaMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 2, 1, 1, 6),
    _CieEsaMode_Type()
)
cieEsaMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieEsaMode.setStatus("current")
if mibBuilder.loadTexts:
    cieEsaMode.setDescription("Indicates current operating mode of the ESA card. This variable directly corresponds to LED status shown on ESA. NOTE: This object is not present for software encryption engines.")
_CieConnections_ObjectIdentity = ObjectIdentity
cieConnections = _CieConnections_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3)
)
_CieNumberOfConnections_Type = Gauge32
_CieNumberOfConnections_Object = MibScalar
cieNumberOfConnections = _CieNumberOfConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 1),
    _CieNumberOfConnections_Type()
)
cieNumberOfConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieNumberOfConnections.setStatus("current")
if mibBuilder.loadTexts:
    cieNumberOfConnections.setDescription("Total number of active, pending and dead crypto connections.")
_CieConnTable_Object = MibTable
cieConnTable = _CieConnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cieConnTable.setStatus("current")
if mibBuilder.loadTexts:
    cieConnTable.setDescription("A table that describes all encrypted IP traffic created by the router, between the protected entity (cieProtectedAddr) and the unprotected entity (cieUnprotectedAddr). Each entry in this table describes a virtual encrypted IP tunnel.")
_CieConnEntry_Object = MibTableRow
cieConnEntry = _CieConnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1)
)
cieConnEntry.setIndexNames(
    (0, "CISCO-IP-ENCRYPTION-MIB", "cieEngineID"),
    (0, "CISCO-IP-ENCRYPTION-MIB", "cieConnIndex"),
)
if mibBuilder.loadTexts:
    cieConnEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieConnEntry.setDescription("This entry describes a connection viz. the protected and unprotected node, status of the connection and number of packets encrypted, decrypted per connection and algorithm used for encrypting data. Each entry also contains a pointer to crypto engine that is performing the encryption.")


class _CieConnIndex_Type(Integer32):
    """Custom type cieConnIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CieConnIndex_Type.__name__ = "Integer32"
_CieConnIndex_Object = MibTableColumn
cieConnIndex = _CieConnIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1, 1),
    _CieConnIndex_Type()
)
cieConnIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cieConnIndex.setStatus("current")
if mibBuilder.loadTexts:
    cieConnIndex.setDescription("A monotonically increasing integer for the sole purpose of indexing the cieConnTable. When it reaches the maximum value, the agent wraps the value back to 1 and may flush existing entries.")
_CieProtectedAddr_Type = IpAddress
_CieProtectedAddr_Object = MibTableColumn
cieProtectedAddr = _CieProtectedAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1, 2),
    _CieProtectedAddr_Type()
)
cieProtectedAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieProtectedAddr.setStatus("current")
if mibBuilder.loadTexts:
    cieProtectedAddr.setDescription("The IP address for protected (secure) node.")
_CieUnprotectedAddr_Type = IpAddress
_CieUnprotectedAddr_Object = MibTableColumn
cieUnprotectedAddr = _CieUnprotectedAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1, 3),
    _CieUnprotectedAddr_Type()
)
cieUnprotectedAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieUnprotectedAddr.setStatus("current")
if mibBuilder.loadTexts:
    cieUnprotectedAddr.setDescription("The IP address of the unprotected (insecure) node in the network.")


class _CieConnStatus_Type(Integer32):
    """Custom type cieConnStatus based on Integer32"""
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
        *(("pendingConnection", 1),
          ("openConnection", 2),
          ("exchangeKeys", 3),
          ("badConnection", 4))
    )


_CieConnStatus_Type.__name__ = "Integer32"
_CieConnStatus_Object = MibTableColumn
cieConnStatus = _CieConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1, 4),
    _CieConnStatus_Type()
)
cieConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    cieConnStatus.setDescription("Integer describing status/type of connection. The pending and bad connections may be removed after 4 minutes of non-activity. Open (active) connections may be removed if they have not transmitted/received traffic in the last cieEncryptionKeyTimeout minutes.")
_CiePktsEncrypted_Type = Counter32
_CiePktsEncrypted_Object = MibTableColumn
ciePktsEncrypted = _CiePktsEncrypted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1, 5),
    _CiePktsEncrypted_Type()
)
ciePktsEncrypted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciePktsEncrypted.setStatus("current")
if mibBuilder.loadTexts:
    ciePktsEncrypted.setDescription("Total number of packets encrypted for this connection.")
_CiePktsDecrypted_Type = Counter32
_CiePktsDecrypted_Object = MibTableColumn
ciePktsDecrypted = _CiePktsDecrypted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1, 6),
    _CiePktsDecrypted_Type()
)
ciePktsDecrypted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciePktsDecrypted.setStatus("current")
if mibBuilder.loadTexts:
    ciePktsDecrypted.setDescription("Total number of packets decrypted for this connection.")
_CiePktsDropped_Type = Counter32
_CiePktsDropped_Object = MibTableColumn
ciePktsDropped = _CiePktsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1, 7),
    _CiePktsDropped_Type()
)
ciePktsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciePktsDropped.setStatus("current")
if mibBuilder.loadTexts:
    ciePktsDropped.setDescription("Total number of packets dropped for this connection. The packets are dropped only in cases where encryption keys are not established between the protected entity and the unprotected entity. An increase in this value indicates the possibility of mis-configured keys.")
_CieLocalTimeEstablished_Type = TimeStamp
_CieLocalTimeEstablished_Object = MibTableColumn
cieLocalTimeEstablished = _CieLocalTimeEstablished_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1, 8),
    _CieLocalTimeEstablished_Type()
)
cieLocalTimeEstablished.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieLocalTimeEstablished.setStatus("current")
if mibBuilder.loadTexts:
    cieLocalTimeEstablished.setDescription("Value of sysUpTime at which the connection was established or re-established.")


class _CieAlgorithmType_Type(Integer32):
    """Custom type cieAlgorithmType based on Integer32"""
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
        *(("des56bitCfb64", 1),
          ("des56bitCfb8", 2),
          ("des40bitCfb64", 3),
          ("des40bitdesCfb8", 4))
    )


_CieAlgorithmType_Type.__name__ = "Integer32"
_CieAlgorithmType_Object = MibTableColumn
cieAlgorithmType = _CieAlgorithmType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 3, 2, 1, 9),
    _CieAlgorithmType_Type()
)
cieAlgorithmType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieAlgorithmType.setStatus("current")
if mibBuilder.loadTexts:
    cieAlgorithmType.setDescription("Type of encryption algorithm used for this connection.")
_CieTestConnection_ObjectIdentity = ObjectIdentity
cieTestConnection = _CieTestConnection_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4)
)
_CieTestConnTable_Object = MibTable
cieTestConnTable = _CieTestConnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cieTestConnTable.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnTable.setDescription("A table of test crypto session entries.")
_CieTestConnEntry_Object = MibTableRow
cieTestConnEntry = _CieTestConnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1)
)
cieTestConnEntry.setIndexNames(
    (0, "CISCO-IP-ENCRYPTION-MIB", "cieTestConnSerialNumber"),
)
if mibBuilder.loadTexts:
    cieTestConnEntry.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnEntry.setDescription("A encryption test entry. A management station wishing to create an entry should first generate a pseudo-random serial number to be used as the index to this sparse table. The station should then create the associated instance of the row status and row owner objects. It must also, either in the same or in successive PDUs, create the associated instance of the address objects. Once the appropriate instance of all the configuration objects have been created, either by an explicit SNMP set request, the row status should be set to active to initiate the request. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo. Once the connection sequence has been activated, it cannot be stopped -- it will run until a crypto connection has been established between source and destination. Once the sequence completes, the management station should retrieve the values of the status objects of interest, and should then delete the entry. In order to prevent old entries from clogging the table, entries will be aged out 30 minutes after they are created.")


class _CieTestConnSerialNumber_Type(Integer32):
    """Custom type cieTestConnSerialNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CieTestConnSerialNumber_Type.__name__ = "Integer32"
_CieTestConnSerialNumber_Object = MibTableColumn
cieTestConnSerialNumber = _CieTestConnSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1, 1),
    _CieTestConnSerialNumber_Type()
)
cieTestConnSerialNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cieTestConnSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnSerialNumber.setDescription("Object which specifies a unique entry in the cieTestConnTable. A management station wishing to initiate a crypto session test operation should use a pseudo-random value for this object when creating an instance of a cieTestConnEntry. The RowStatus semantics of the cieTestConnEntryStatus object will prevent access conflicts.")
_CieTestConnProtectedAddr_Type = IpAddress
_CieTestConnProtectedAddr_Object = MibTableColumn
cieTestConnProtectedAddr = _CieTestConnProtectedAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1, 2),
    _CieTestConnProtectedAddr_Type()
)
cieTestConnProtectedAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cieTestConnProtectedAddr.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnProtectedAddr.setDescription("The IP address of the protected (secure) node, for the test connection.")
_CieTestConnUnprotectedAddr_Type = IpAddress
_CieTestConnUnprotectedAddr_Object = MibTableColumn
cieTestConnUnprotectedAddr = _CieTestConnUnprotectedAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1, 3),
    _CieTestConnUnprotectedAddr_Type()
)
cieTestConnUnprotectedAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cieTestConnUnprotectedAddr.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnUnprotectedAddr.setDescription("The IP address of the unprotected (insecure) node for the test connection.")


class _CieTestConnTrapOnCompletion_Type(TruthValue):
    """Custom type cieTestConnTrapOnCompletion based on TruthValue"""
    defaultValue = 2


_CieTestConnTrapOnCompletion_Type.__name__ = "TruthValue"
_CieTestConnTrapOnCompletion_Object = MibTableColumn
cieTestConnTrapOnCompletion = _CieTestConnTrapOnCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1, 4),
    _CieTestConnTrapOnCompletion_Type()
)
cieTestConnTrapOnCompletion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cieTestConnTrapOnCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnTrapOnCompletion.setDescription("Specifies whether or not a cieTestCompletion trap should be issued on completion of test crypto session. If such a trap is desired, it is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the trap to be delivered.")
_CieTestConnCryptoMapName_Type = DisplayString
_CieTestConnCryptoMapName_Object = MibTableColumn
cieTestConnCryptoMapName = _CieTestConnCryptoMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1, 5),
    _CieTestConnCryptoMapName_Type()
)
cieTestConnCryptoMapName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cieTestConnCryptoMapName.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnCryptoMapName.setDescription("Specifies name of the crypto map already configured on the router. A crypto map along with its tag number fully specifies the enryption policy, such as type of algorithm to be used, the name of the peer router and access list.")


class _CieTestConnCryptoMapTagNumber_Type(Integer32):
    """Custom type cieTestConnCryptoMapTagNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CieTestConnCryptoMapTagNumber_Type.__name__ = "Integer32"
_CieTestConnCryptoMapTagNumber_Object = MibTableColumn
cieTestConnCryptoMapTagNumber = _CieTestConnCryptoMapTagNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1, 6),
    _CieTestConnCryptoMapTagNumber_Type()
)
cieTestConnCryptoMapTagNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cieTestConnCryptoMapTagNumber.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnCryptoMapTagNumber.setDescription("Specifies tag number of the crypto map already configured on the router. A crypto map along with its tag number fully specifies the enryption policy, such as type of algorithm to be used, the name of the peer router and access list.")


class _CieTestConnSessionStatus_Type(Integer32):
    """Custom type cieTestConnSessionStatus based on Integer32"""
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
        *(("inProgress", 1),
          ("fail", 2),
          ("success", 3),
          ("badCryptoMapName", 4))
    )


_CieTestConnSessionStatus_Type.__name__ = "Integer32"
_CieTestConnSessionStatus_Object = MibTableColumn
cieTestConnSessionStatus = _CieTestConnSessionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1, 7),
    _CieTestConnSessionStatus_Type()
)
cieTestConnSessionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cieTestConnSessionStatus.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnSessionStatus.setDescription("Set to a value that indicates whether a crypto session was successfully established, failed or the connection establishment process is in progress. If the specified crypto map is not configured, value is set to badCryptoMapName.")
_CieTestConnEntryOwner_Type = OwnerString
_CieTestConnEntryOwner_Object = MibTableColumn
cieTestConnEntryOwner = _CieTestConnEntryOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1, 8),
    _CieTestConnEntryOwner_Type()
)
cieTestConnEntryOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cieTestConnEntryOwner.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnEntryOwner.setDescription("The entity that configured this entry.")


class _CieTestConnEntryStatus_Type(RowStatus):
    """Custom type cieTestConnEntryStatus based on RowStatus"""
    defaultValue = 4


_CieTestConnEntryStatus_Type.__name__ = "RowStatus"
_CieTestConnEntryStatus_Object = MibTableColumn
cieTestConnEntryStatus = _CieTestConnEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 1, 4, 1, 1, 9),
    _CieTestConnEntryStatus_Type()
)
cieTestConnEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cieTestConnEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cieTestConnEntryStatus.setDescription("The status of this table entry. Once the entry status is set to active, the associate entry cannot be modified until the sequence completes (cieTestConnSessionStatus has value other than inprogress ).")
_CieMIBTrapPrefix_ObjectIdentity = ObjectIdentity
cieMIBTrapPrefix = _CieMIBTrapPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 2)
)
_CieMIBTraps_ObjectIdentity = ObjectIdentity
cieMIBTraps = _CieMIBTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 2, 0)
)
_CieMIBConformance_ObjectIdentity = ObjectIdentity
cieMIBConformance = _CieMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 3)
)
_CieMIBCompliances_ObjectIdentity = ObjectIdentity
cieMIBCompliances = _CieMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 3, 1)
)
_CieMIBGroups_ObjectIdentity = ObjectIdentity
cieMIBGroups = _CieMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 3, 2)
)

# Managed Objects groups

cieMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 3, 2, 1)
)
cieMIBGroup.setObjects(
      *(("CISCO-IP-ENCRYPTION-MIB", "cieConfiguredAlgorithms"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieEncryptionKeyTimeout"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieNumberOfCryptoEngines"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieEngineID"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieEngineCardIndex"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieEnginePublicKey"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieEsaTampered"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieEsaAuthenticated"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieEsaMode"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieNumberOfConnections"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieProtectedAddr"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieUnprotectedAddr"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieConnStatus"),
        ("CISCO-IP-ENCRYPTION-MIB", "ciePktsEncrypted"),
        ("CISCO-IP-ENCRYPTION-MIB", "ciePktsDecrypted"),
        ("CISCO-IP-ENCRYPTION-MIB", "ciePktsDropped"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieLocalTimeEstablished"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieAlgorithmType"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnProtectedAddr"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnUnprotectedAddr"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnTrapOnCompletion"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnCryptoMapName"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnCryptoMapTagNumber"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnSessionStatus"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnEntryOwner"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnEntryStatus"))
)
if mibBuilder.loadTexts:
    cieMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cieMIBGroup.setDescription("A collection of objects providing information about IP crypto subsystem.")


# Notification objects

cieTestCompletion = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 2, 0, 1)
)
cieTestCompletion.setObjects(
      *(("CISCO-IP-ENCRYPTION-MIB", "cieTestConnSessionStatus"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnProtectedAddr"),
        ("CISCO-IP-ENCRYPTION-MIB", "cieTestConnUnprotectedAddr"))
)
if mibBuilder.loadTexts:
    cieTestCompletion.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cieTestCompletion.setDescription("A cieTestCompletion trap is sent at the completion of a crypto session establishment if such a trap was requested when the sequence was initiated. ")


# Notifications groups


# Agent capabilities


# Module compliance

cieMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 52, 3, 1, 1)
)
cieMIBCompliance.setObjects(
    ("CISCO-IP-ENCRYPTION-MIB", "cieMIBGroup")
)
if mibBuilder.loadTexts:
    cieMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cieMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Encryption MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-ENCRYPTION-MIB",
    **{"ciscoIpEncryptionMIB": ciscoIpEncryptionMIB,
       "ciscoIpEncryptionMIBObjects": ciscoIpEncryptionMIBObjects,
       "cieConfig": cieConfig,
       "cieConfiguredAlgorithms": cieConfiguredAlgorithms,
       "cieEncryptionKeyTimeout": cieEncryptionKeyTimeout,
       "cieNumberOfCryptoEngines": cieNumberOfCryptoEngines,
       "cieEngineStatus": cieEngineStatus,
       "cieEngineStatusTable": cieEngineStatusTable,
       "cieEngineStatusEntry": cieEngineStatusEntry,
       "cieEngineID": cieEngineID,
       "cieEngineCardIndex": cieEngineCardIndex,
       "cieEnginePublicKey": cieEnginePublicKey,
       "cieEsaTampered": cieEsaTampered,
       "cieEsaAuthenticated": cieEsaAuthenticated,
       "cieEsaMode": cieEsaMode,
       "cieConnections": cieConnections,
       "cieNumberOfConnections": cieNumberOfConnections,
       "cieConnTable": cieConnTable,
       "cieConnEntry": cieConnEntry,
       "cieConnIndex": cieConnIndex,
       "cieProtectedAddr": cieProtectedAddr,
       "cieUnprotectedAddr": cieUnprotectedAddr,
       "cieConnStatus": cieConnStatus,
       "ciePktsEncrypted": ciePktsEncrypted,
       "ciePktsDecrypted": ciePktsDecrypted,
       "ciePktsDropped": ciePktsDropped,
       "cieLocalTimeEstablished": cieLocalTimeEstablished,
       "cieAlgorithmType": cieAlgorithmType,
       "cieTestConnection": cieTestConnection,
       "cieTestConnTable": cieTestConnTable,
       "cieTestConnEntry": cieTestConnEntry,
       "cieTestConnSerialNumber": cieTestConnSerialNumber,
       "cieTestConnProtectedAddr": cieTestConnProtectedAddr,
       "cieTestConnUnprotectedAddr": cieTestConnUnprotectedAddr,
       "cieTestConnTrapOnCompletion": cieTestConnTrapOnCompletion,
       "cieTestConnCryptoMapName": cieTestConnCryptoMapName,
       "cieTestConnCryptoMapTagNumber": cieTestConnCryptoMapTagNumber,
       "cieTestConnSessionStatus": cieTestConnSessionStatus,
       "cieTestConnEntryOwner": cieTestConnEntryOwner,
       "cieTestConnEntryStatus": cieTestConnEntryStatus,
       "cieMIBTrapPrefix": cieMIBTrapPrefix,
       "cieMIBTraps": cieMIBTraps,
       "cieTestCompletion": cieTestCompletion,
       "cieMIBConformance": cieMIBConformance,
       "cieMIBCompliances": cieMIBCompliances,
       "cieMIBCompliance": cieMIBCompliance,
       "cieMIBGroups": cieMIBGroups,
       "cieMIBGroup": cieMIBGroup}
)
